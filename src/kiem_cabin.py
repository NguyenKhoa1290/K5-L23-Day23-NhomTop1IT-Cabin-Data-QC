"""kiem_cabin.py — script QC lô cabin, Day 23 · GĐ2 (bản học viên).

Chạy:   python src/kiem_cabin.py lo/CAB-B01 --out report.csv
Chấm thử trên lô luyện:  python src/kiem_cabin.py luyen/CAB-L01 --out r.csv
                         python src/cham_report.py r.csv luyen/dap_an_CAB-L01.csv

Mỗi dòng report là MỘT CÂU HỎI cho người kiểm, chưa phải kết luận (Day 21).
Cột report: phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet
  phan      : hoso | dms | oms
  doi_tuong : hoso -> tên file / consent_id / person_id / "ma_tran"
              dms  -> mã clip        oms -> image_id
  vi_tri    : dms  -> "start-end" (frame, tính cả hai đầu), để trống nếu cấp clip
              oms  -> "ann=<id>[;<id>...]"
              hoso -> tên cột liên quan: file | ghi_chu | consent_id | split; ô ma trận: "<phu_kien>|<light>"
  muc       : cao | tb | thap

Đã có sẵn (lấy từ script trong video Day 21, 22, 23):
  hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban
Phần TODO-1 … TODO-7 là phần bắt buộc của Lab. Phần TUỲ CHỌN (+) có điểm cộng.
Được nhờ trợ lý AI viết code, nhưng: quy tắc lấy từ guideline, không để AI đoán;
chạy thử trên dòng sai cố ý và dòng đúng trước khi tin; không dán ảnh mặt vào AI.
"""
import argparse, csv, json, math, os, re, statistics
from collections import Counter, defaultdict

from cabin_chuan import (GIA_TRI, SU_KIEN, SO_FRAME_TOI_THIEU, SKELETON, EAR_DIEM, GHE,
                         THUOC_TINH_PERSON, CAP_POSE, MOC_DAU, NGUONG_POSE_VISIBLE,
                         doc_csv, ear_mat, mar, runs, doc_coco)

FLAGS = []
def flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet):
    FLAGS.append(dict(phan=phan, doi_tuong=str(doi_tuong), vi_tri=vi_tri, quy_tac=quy_tac,
                      muc=muc, bai=bai, chi_tiet=chi_tiet))

def gop_frame(frames, gap=1):
    """[3,4,5,9,10] -> [[3,5],[9,10]]: gộp frame liền nhau để báo theo đoạn."""
    out = []
    for f in sorted(set(frames)):
        if out and f - out[-1][1] <= gap: out[-1][1] = f
        else: out.append([f, f])
    return out

# =====================================================================
# Nạp lô — đã viết sẵn, không cần sửa
# =====================================================================
def nap_lo(lo):
    L = {}
    hd, dd, od = (os.path.join(lo, x) for x in ("hoso", "dms", "oms"))
    L["manifest"] = doc_csv(os.path.join(hd, "manifest.csv"))
    L["nguoi"] = {r["person_id"]: r for r in doc_csv(os.path.join(hd, "nguoi_tham_gia.csv"))}
    L["phieu"] = {r["consent_id"]: r for r in doc_csv(os.path.join(hd, "phieu_dong_y.csv"))}
    L["chia_tap"] = {r["file"]: r["split"] for r in doc_csv(os.path.join(hd, "chia_tap.csv"))}
    L["kich_ban"] = {r["scenario"]: r for r in doc_csv(os.path.join(hd, "kich_ban.csv"))}
    L["muc_tieu"] = json.load(open(os.path.join(hd, "muc_tieu.json"), encoding="utf-8"))
    # DMS
    L["frames"] = defaultdict(list)                    # clip -> list dòng frames.csv (đã sắp theo frame)
    for r in doc_csv(os.path.join(dd, "frames.csv")):
        L["frames"][r["clip"]].append(r)
    for c in L["frames"]:
        L["frames"][c].sort(key=lambda r: int(r["frame"]))
    L["events"] = defaultdict(list)                    # clip -> list dòng events.csv
    for r in doc_csv(os.path.join(dd, "events.csv")):
        L["events"][r["clip"]].append(r)
    L["diem"] = defaultdict(list)                      # (clip, frame) -> list dòng face_points.csv
    with open(os.path.join(dd, "face_points.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            L["diem"][(r["clip"], int(r["frame"]))].append(r)
    # OMS
    L["coco"], L["ten_lop"] = doc_coco(os.path.join(od, "instances_default.json"))
    L["anh"] = defaultdict(list)                       # image_id -> list annotation
    for a in L["coco"]["annotations"]:
        L["anh"][a["image_id"]].append(a)
    L["pose"] = defaultdict(dict)                      # person_ann_id -> {point: dòng pose_points.csv}
    for r in doc_csv(os.path.join(od, "pose_points.csv")):
        L["pose"][int(r["person_ann_id"])][int(r["point"])] = r
    L["vung_ghe"] = json.load(open(os.path.join(od, "so_do_ghe.json"), encoding="utf-8"))["vung"]
    return L

def diem_dung_duoc(L, clip, frame):
    """dict point_id -> (x, y) cho các điểm có toạ độ và không Outside."""
    return {int(p["point_id"]): (float(p["x"]), float(p["y"]))
            for p in L["diem"][(clip, frame)] if p["x"] != "" and p["outside"] == "0"}

# =====================================================================
# ĐÃ CÓ SẴN — bản cơ bản theo video
# =====================================================================
def hoso_danh_tinh_co_ban(L):
    """Video Day 23 · chặng 2: bắt tên dạng Ho_Ten và GPS có kèm toạ độ (không cờ 'GPS tắt')."""
    bt_ten = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+")
    bt_gps = re.compile(r"(?i)\bgps\b[^0-9-]{0,15}-?\d{1,3}\.\d+")
    for r in L["manifest"]:
        cot_ten = [c for c in ("file", "ghi_chu") if bt_ten.search(r[c])]
        if cot_ten:
            flag("hoso", r["file"], "+".join(cot_ten), "danh_tinh_ten", "cao", "Ô 2", "lộ tên dạng Ho_Ten")
        cot_gps = [c for c in ("file", "ghi_chu") if bt_gps.search(r[c])]
        if cot_gps:
            flag("hoso", r["file"], "+".join(cot_gps), "danh_tinh_gps", "cao", "Ô 2", "lộ toạ độ kèm GPS")

def hoso_thieu_phieu_co_ban(L):
    """Video: ai chưa có mã phiếu thì in THIEU PHIEU. (Bản này còn ngây thơ — xem TODO-1.)"""
    for r in L["manifest"]:
        if not r["consent_id"]:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2", "THIEU PHIEU")

def dms_bang_su_kien(L):
    """Video Day 21 · chặng 5: check_events.py (đã sửa: nhắm mắt <= 15 frame là quá ngắn)."""
    for clip, evs in L["events"].items():
        for e in evs:
            s, t, ten = int(e["start"]), int(e["end"]), e["event"]
            if t < s:
                flag("dms", clip, f"{t}-{s}", "end_nho_hon_start", "cao", "DMS", f"dòng {e['row']}: end < start")
                continue
            if t - s + 1 < SO_FRAME_TOI_THIEU.get(ten, 1):
                flag("dms", clip, f"{s}-{t}", "su_kien_qua_ngan", "cao", "DMS", f"dòng {e['row']}: {ten} {t-s+1} frame")

def oms_bai1_co_ban(L):
    """Video Day 22 (kiem_oms.py) + Day 23 (check_oms.py đã sửa: chỉ đếm person, trừ 1 người lớn + 1 trẻ)."""
    ten = L["ten_lop"]
    for img, anns in L["anh"].items():
        ghe = defaultdict(list)
        for a in anns:
            if ten[a["category_id"]] != "person":
                continue
            at = a.get("attributes", {})
            thieu = [k for k in ("seat", "age", "belt") if not at.get(k)]
            if thieu:
                flag("oms", img, f"ann={a['id']}", "thieu_thuoc_tinh", "cao", "Bài 1", "THIEU " + ",".join(thieu))
            if at.get("age") == "child" and at.get("seat") == "S1":
                flag("oms", img, f"ann={a['id']}", "tre_ghe_lai", "cao", "Bài 1", "TRE O GHE LAI")
            if at.get("seat"):
                ghe[at["seat"]].append(a)
        for s, ps in ghe.items():
            tuoi = [p.get("attributes", {}).get("age") or "chua_gan" for p in ps]
            if len(ps) > 1 and not (len(ps) == 2 and {"adult", "child"} == set(tuoi)):
                flag("oms", img, "ann=" + ";".join(str(p["id"]) for p in ps), "trung_ghe", "cao", "Bài 1", f"ghế {s}: {tuoi}")

# =====================================================================
# TODO — BẮT BUỘC
# =====================================================================
def todo1_hoso_phieu(L):
    """TODO-1 (Ô 2). Thay hoso_thieu_phieu_co_ban bằng kiểm phiếu thật sự:
    - chỉ clip source=real mới cần phiếu (synthetic không có người thật);
    - consent_id phải có trong phieu_dong_y.csv và đúng person_id của clip;
    - phiếu hợp lệ: đủ 6 ô tick (muc_dich, du_lieu, thoi_han, rut_lai, lien_he, don_vi),
      nguoi_tick = nguoi_tham_gia (tự nguyện), trang_thai khác da_rut.
    Gợi ý: báo theo từng file của manifest, doi_tuong = tên file.
    """
    muc_phieu = ("muc_dich", "du_lieu", "thoi_han", "rut_lai", "lien_he", "don_vi")
    for r in L["manifest"]:
        if r["source"] != "real":
            continue
        cid = r["consent_id"].strip()
        if not cid:
            flag("hoso", r["file"], "consent_id", "thieu_phieu", "cao", "Ô 2",
                 f"clip thật ({r['person_id']}) thiếu consent_id")
            continue
        p = L["phieu"].get(cid)
        if p is None:
            flag("hoso", r["file"], "consent_id", "phieu_khong_ton_tai", "cao", "Ô 2",
                 f"mã phiếu {cid} không có trong phieu_dong_y.csv")
            continue
        if p["person_id"] != r["person_id"]:
            flag("hoso", r["file"], "consent_id", "phieu_sai_nguoi", "cao", "Ô 2",
                 f"phiếu {cid} của {p['person_id']} != {r['person_id']}")
            continue
        ly_do = []
        thieu = [k for k in muc_phieu if p.get(k) != "1"]
        if thieu:
            ly_do.append("thiếu mục: " + ",".join(thieu))
        if p.get("nguoi_tick") != "nguoi_tham_gia":
            ly_do.append(f"nguoi_tick={p.get('nguoi_tick')}")
        if p.get("trang_thai") != "hieu_luc":
            ly_do.append(f"trang_thai={p.get('trang_thai')}")
        if ly_do:
            flag("hoso", r["file"], "consent_id", "phieu_khong_hop_le", "cao", "Ô 2",
                 f"phiếu {cid}: " + "; ".join(ly_do))

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3).
    a) chia_tap.csv: synthetic không được nằm ở test; một person_id không được có clip ở cả train và test
       (báo doi_tuong = person_id).
    b) Ma trận phủ: đếm clip THẬT theo (phu_kien của người, light). Phụ kiện lấy từ nguoi_tham_gia.csv
       qua person_id. Ô nào < muc_tieu.json["muc_tieu_moi_o"] -> flag("hoso", "ma_tran", "kinh|ham", "o_thieu", ...).
    """
    tap_cua_nguoi = defaultdict(set)
    dem_ma_tran = Counter()
    for r in L["manifest"]:
        sp = L["chia_tap"].get(r["file"], "").strip()
        if sp:
            if r["source"] != "real" and sp == "test":
                flag("hoso", r["file"], "split", "synth_trong_test", "cao", "Ô 3",
                     f"dữ liệu {r['source']} nằm trong tập test")
            tap_cua_nguoi[r["person_id"]].add(sp)
        if r["source"] == "real":
            pk = L["nguoi"].get(r["person_id"], {}).get("phu_kien", "")
            if pk:
                dem_ma_tran[(pk, r["light"])] += 1
    for pid, sps in sorted(tap_cua_nguoi.items()):
        if len(sps) > 1:
            flag("hoso", pid, "split", "ro_ri_nguoi", "cao", "Ô 1",
                 f"{pid} xuất hiện ở nhiều tập: {','.join(sorted(sps))}")
    mt = L["muc_tieu"]["muc_tieu_moi_o"]
    for pk in L["muc_tieu"]["hang"]:
        for lt in L["muc_tieu"]["cot"]:
            n = dem_ma_tran[(pk, lt)]
            if n < mt:
                flag("hoso", "ma_tran", f"{pk}|{lt}", "o_thieu", "tb", "Ô 1",
                     f"{n} clip thật < mục tiêu {mt}")

def todo3_dms_su_kien_vs_frame(L):
    """TODO-3 (DMS). Đối chiếu hai chiều giữa events.csv và nhãn từng frame:
    a) trong một sự kiện eyes_closed không được có frame eye=open; sự kiện yawn/phone phải có
       ít nhất một nửa số frame mouth=yawn / gaze=phone;
    b) đoạn eye=closed liên tục >= 16 frame, mouth=yawn >= 30, gaze=phone >= 30 mà không có
       sự kiện cùng loại phủ ít nhất một nửa -> thiếu sự kiện.
    Hàm runs() trong cabin_chuan trả về các đoạn liên tiếp.
    Sau giờ thực hành, bổ sung nhãn frame ngoài GIA_TRI và hai sự kiện cùng loại chồng nhau.
    Dùng các mã quy tắc trong bảng mã QC để report được chấm đúng loại lỗi.
    """
    # Mỗi sự kiện ứng với nhãn frame nào: (cột, giá trị)
    NHAN_SU_KIEN = {"eyes_closed": ("eye", "closed"), "yawn": ("mouth", "yawn"), "phone": ("gaze", "phone")}
    clips = sorted(set(L["frames"]) | set(L["events"]))
    for clip in clips:
        frs = L["frames"].get(clip, [])
        nhan = {int(r["frame"]): r for r in frs}            # frame -> dòng frames.csv
        so_frame = [int(r["frame"]) for r in frs]

        # --- gia_tri_khong_hop_le: nhãn frame ngoài tập GIA_TRI (kể cả ô trống) ---
        sai = defaultdict(list)                              # (cột, giá trị) -> list frame
        for r in frs:
            for cot, hop_le in GIA_TRI.items():
                if r.get(cot, "") not in hop_le:
                    sai[(cot, r.get(cot, ""))].append(int(r["frame"]))
        for (cot, gt), fs in sorted(sai.items()):
            for s, t in gop_frame(fs):
                flag("dms", clip, f"{s}-{t}", "gia_tri_khong_hop_le", "cao", "DMS",
                     f"{cot}='{gt}' không thuộc {GIA_TRI[cot]} ({t-s+1} frame)")

        # Chỉ xét sự kiện có khoảng hợp lệ (end < start đã do dms_bang_su_kien báo)
        evs = [e for e in L["events"].get(clip, []) if int(e["end"]) >= int(e["start"])]

        # --- chong_lan: hai sự kiện cùng loại giao nhau ---
        theo_loai = defaultdict(list)
        for e in evs:
            theo_loai[e["event"]].append(e)
        for ten, ds in theo_loai.items():
            ds = sorted(ds, key=lambda e: int(e["start"]))
            for i in range(len(ds)):
                for j in range(i + 1, len(ds)):
                    a, b = ds[i], ds[j]
                    if int(b["start"]) > int(a["end"]):
                        break
                    s, t = int(b["start"]), min(int(a["end"]), int(b["end"]))
                    flag("dms", clip, f"{s}-{t}", "chong_lan", "cao", "DMS",
                         f"dòng {a['row']} và {b['row']}: hai sự kiện {ten} chồng nhau")

        # --- su_kien_vs_frame: sự kiện đã gán nhưng nhãn frame bên trong không khớp ---
        for e in evs:
            ten, s, t = e["event"], int(e["start"]), int(e["end"])
            if ten not in NHAN_SU_KIEN or t - s + 1 < SO_FRAME_TOI_THIEU[ten]:
                continue                                     # quá ngắn: đã báo su_kien_qua_ngan
            cot, gt = NHAN_SU_KIEN[ten]
            trong = [nhan[f] for f in range(s, t + 1) if f in nhan]
            if not trong:
                continue
            if ten == "eyes_closed":
                mo = [int(r["frame"]) for r in trong if r["eye"] == "open"]
                if mo:
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: eyes_closed nhưng {len(mo)}/{len(trong)} frame eye=open")
            else:
                khop = sum(r[cot] == gt for r in trong)
                if khop < 0.5 * len(trong):
                    flag("dms", clip, f"{s}-{t}", "su_kien_vs_frame", "cao", "DMS",
                         f"dòng {e['row']}: {ten} nhưng chỉ {khop}/{len(trong)} frame {cot}={gt}")

        # --- frame_thieu_su_kien: đoạn nhãn frame đủ dài mà không có sự kiện phủ >= 50% ---
        # Sự kiện ghi ngược (end < start) vẫn là có sự kiện — lỗi đó đã báo end_nho_hon_start,
        # nên khi tính độ phủ dùng khoảng đã đảo đúng chiều để không cờ trùng.
        khoang_sk = defaultdict(list)
        for e in L["events"].get(clip, []):
            a, b = int(e["start"]), int(e["end"])
            khoang_sk[e["event"]].append((min(a, b), max(a, b)))
        for ten, (cot, gt) in NHAN_SU_KIEN.items():
            for i0, i1 in runs([r[cot] == gt for r in frs]):
                s, t = so_frame[i0], so_frame[i1]
                dai = t - s + 1
                if dai < SO_FRAME_TOI_THIEU[ten]:
                    continue
                phu = max((max(0, min(t, b) - max(s, a) + 1) for a, b in khoang_sk[ten]), default=0)
                if phu < 0.5 * dai:
                    flag("dms", clip, f"{s}-{t}", "frame_thieu_su_kien", "cao", "DMS",
                         f"{cot}={gt} liên tục {dai} frame nhưng không có sự kiện {ten} phủ (phủ {phu})")

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — NGƯỠNG THEO TỪNG CLIP.
    - EAR mỗi mắt: ear_mat(diem, "mattrai") / ear_mat(diem, "matphai") (6 trên 8 điểm, xem cabin_chuan).
    - Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open của chính clip đó.
    - Cờ đoạn >= 5 frame: eye=open mà EAR < 45% mức mở (mỗi mắt xét riêng).
    Đừng dùng một ngưỡng chung 0,2 cho mọi người: thử rồi xem clip đeo kính trong lô luyện.
    Mỗi cờ là câu hỏi: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)? -> mở video.
    """
    TI_LE, DAI_TOI_THIEU = 0.45, 5
    for clip, frs in L["frames"].items():
        so_frame = [int(r["frame"]) for r in frs]
        mo_nhan = [r["eye"] == "open" for r in frs]
        doan = []                                            # [start, end, mat, ear_min, muc_mo]
        for mat in ("mattrai", "matphai"):
            ear = [ear_mat(diem_dung_duoc(L, clip, f), mat) for f in so_frame]
            ear_mo = [e for e, m in zip(ear, mo_nhan) if m and e is not None]
            if len(ear_mo) < 10:
                continue                                     # quá ít frame mở để có mức chuẩn
            muc_mo = statistics.median(ear_mo)
            if muc_mo <= 0:
                continue
            thap = [m and e is not None and e < TI_LE * muc_mo for e, m in zip(ear, mo_nhan)]
            for i0, i1 in runs(thap):
                if i1 - i0 + 1 >= DAI_TOI_THIEU:
                    doan.append([so_frame[i0], so_frame[i1], mat,
                                 min(ear[i0:i1 + 1]), muc_mo])
        # Gộp đoạn của hai mắt chồng/kề nhau thành một cờ
        doan.sort()
        gop = []
        for d in doan:
            if gop and d[0] <= gop[-1][1] + 1:
                g = gop[-1]
                g[1] = max(g[1], d[1]); g[2].add(d[2]); g[3] = min(g[3], d[3]); g[4][d[2]] = d[4]
            else:
                gop.append([d[0], d[1], {d[2]}, d[3], {d[2]: d[4]}])
        for s, t, mats, ear_min, muc in gop:
            mo_ta = ", ".join(f"{m} mức mở {muc[m]:.3f}" for m in sorted(mats))
            flag("dms", clip, f"{s}-{t}", "ear_vs_nhan", "tb", "Bài 3",
                 f"eye=open nhưng EAR < {TI_LE:.0%} mức mở ({t-s+1} frame, EAR min {ear_min:.3f}; {mo_ta})"
                 " -> nhãn sai hay điểm mắt sai (lóa kính)?")

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3, Facial Landmark 50). Với mỗi (clip, frame):
    - Point ID lặp trong group; skeleton thiếu hẳn (mọi điểm của skeleton không có dòng nào);
    - điểm vừa occluded=1 vừa outside=1;
    - trái/phải THEO ẢNH: trung bình x của mattrai (14–21) phải nhỏ hơn matphai (22–29);
      longmaytrai (0–4) nhỏ hơn longmayphai (5–9).
    Gộp các frame liền nhau bằng gop_frame() để báo theo đoạn.
    """
    for clip, rows in L["frames"].items():
        loi = defaultdict(list)
        chi_tiet_loi = defaultdict(set)
        for r in rows:
            fr = int(r["frame"])
            pts = L["diem"].get((clip, fr), [])
            # 1. Trùng Point ID trong cùng group
            dem_theo_nhom = defaultdict(Counter)
            for p in pts:
                dem_theo_nhom[p.get("group", "")][p["point_id"]] += 1
            trung_ids = sorted({pid for c in dem_theo_nhom.values() for pid, n in c.items() if n > 1}, key=int)
            if trung_ids:
                loi["trung_point_id"].append(fr)
                chi_tiet_loi["trung_point_id"].update(trung_ids)
            # 2. Thiếu hẳn skeleton (mọi điểm của skeleton không có dòng nào)
            co_sk = {p["skeleton"] for p in pts}
            thieu_sk = [sk for sk in SKELETON if sk not in co_sk]
            if thieu_sk:
                loi["thieu_skeleton"].append(fr)
                chi_tiet_loi["thieu_skeleton"].update(thieu_sk)
            # 3. Điểm vừa occluded=1 vừa outside=1
            occ_out_ids = sorted({p["point_id"] for p in pts if p["occluded"] == "1" and p["outside"] == "1"}, key=int)
            if occ_out_ids:
                loi["occ_va_out"].append(fr)
                chi_tiet_loi["occ_va_out"].update(occ_out_ids)
            # 4. Đảo trái/phải THEO ẢNH (mattrai < matphai, longmaytrai < longmayphai)
            d = diem_dung_duoc(L, clip, fr)
            cap_dao = []
            for trai, phai in (("mattrai", "matphai"), ("longmaytrai", "longmayphai")):
                xs_l = [d[i][0] for i in SKELETON[trai] if i in d]
                xs_r = [d[i][0] for i in SKELETON[phai] if i in d]
                if xs_l and xs_r and (sum(xs_l) / len(xs_l)) >= (sum(xs_r) / len(xs_r)):
                    cap_dao.append(f"{trai}>={phai}")
            if cap_dao:
                loi["dao_trai_phai"].append(fr)
                chi_tiet_loi["dao_trai_phai"].update(cap_dao)
        mo_ta = {
            "trung_point_id": lambda: "lặp point_id: " + ",".join(sorted(chi_tiet_loi["trung_point_id"], key=int)),
            "thieu_skeleton": lambda: "thiếu skeleton: " + ",".join(sorted(chi_tiet_loi["thieu_skeleton"])),
            "occ_va_out": lambda: "điểm vừa occluded vừa outside: " + ",".join(sorted(chi_tiet_loi["occ_va_out"], key=int)),
            "dao_trai_phai": lambda: "đảo trái/phải theo ảnh: " + ",".join(sorted(chi_tiet_loi["dao_trai_phai"])),
        }
        for quy_tac, fs in loi.items():
            for s, e in gop_frame(fs):
                flag("dms", clip, f"{s}-{e}", quy_tac, "cao", "Bài 3", mo_ta[quy_tac]())

def todo6_bai2_mat_na(L):
    """TODO-6 (Bài 2, mặt nạ dây an toàn; category 'seatbelt', attributes part/seat).
    - person belt=fastened mà ghế đó không có mặt nạ part=diagonal;
    - cổ tay (pose 10, 11) Visible nằm trong mặt nạ dây chéo -> mặt nạ phủ tay (chỉ tô pixel nhìn thấy);
    - hai mặt nạ trùng nhau > 30% diện tích mặt nạ nhỏ hơn.
    Gợi ý: vẽ polygon ra ảnh nhị phân bằng PIL.ImageDraw.polygon rồi so pixel (numpy).
    """
    ten = L["ten_lop"]
    coco = L["coco"]
    images = {i["id"]: i for i in coco["images"]}

    try:
        import numpy as np
        from PIL import Image, ImageDraw
    except ImportError:
        return

    for image_id, anns in L["anh"].items():
        thong_tin_anh = images.get(image_id)
        if thong_tin_anh is None:
            continue
        rong, cao = int(thong_tin_anh["width"]), int(thong_tin_anh["height"])

        belts = [a for a in anns if ten[a["category_id"]] == "seatbelt"]
        diagonal_theo_ghe = defaultdict(list)
        for belt in belts:
            at = belt.get("attributes", {})
            if at.get("part") == "diagonal" and at.get("seat"):
                diagonal_theo_ghe[at["seat"]].append(belt)

        for person in anns:
            if ten[person["category_id"]] != "person":
                continue
            at = person.get("attributes", {})
            seat = at.get("seat")
            if at.get("belt") == "fastened" and seat and not diagonal_theo_ghe.get(seat):
                flag("oms", image_id, f"ann={person['id']}", "thieu_mat_na", "cao", "Bài 2",
                     f"person ở ghế {seat} fastened nhưng thiếu mặt nạ diagonal")

        masks = {}
        for belt in belts:
            mask = Image.new("L", (rong, cao), 0)
            draw = ImageDraw.Draw(mask)
            co_pixel = False
            for poly in belt.get("segmentation", []):
                if len(poly) >= 6:
                    points = [(poly[i], poly[i + 1]) for i in range(0, len(poly), 2)]
                    draw.polygon(points, fill=1)
                    co_pixel = True
            if co_pixel:
                masks[belt["id"]] = np.asarray(mask, dtype=np.uint8)

        diagonal_belts = [b for b in belts if b.get("attributes", {}).get("part") == "diagonal"]
        for belt in diagonal_belts:
            mask = masks.get(belt["id"])
            if mask is None:
                continue
            for person_id, points in L["pose"].items():
                person_ann = next((a for a in anns if a["id"] == person_id), None)
                if person_ann is None:
                    continue
                for point_id in (10, 11):
                    point = points.get(point_id)
                    if not point or point["image_id"] != str(image_id):
                        continue
                    if point["x"] == "" or point["occluded"] == "1" or point["outside"] == "1":
                        continue
                    x, y = int(round(float(point["x"]))), int(round(float(point["y"])))
                    if 0 <= x < rong and 0 <= y < cao and mask[y, x] == 1:
                        flag("oms", image_id,
                             f"ann={belt['id']};{person_id}",
                             "mat_na_phu_tay", "cao", "Bài 2",
                             f"cổ tay pose {point_id} Visible nằm trong mặt nạ dây {belt['id']}")
                        break

        for i, a in enumerate(belts):
            ma_a = masks.get(a["id"])
            if ma_a is None:
                continue
            dien_tich_a = int(ma_a.sum())
            for b in belts[i + 1:]:
                ma_b = masks.get(b["id"])
                if ma_b is None:
                    continue
                dien_tich_b = int(ma_b.sum())
                giao = int(np.logical_and(ma_a, ma_b).sum())
                be_hon = min(dien_tich_a, dien_tich_b)
                if be_hon > 0 and giao / be_hon > 0.30:
                    flag("oms", image_id,
                         f"ann={a['id']};{b['id']}",
                         "mat_na_trung", "cao", "Bài 2",
                         f"hai mặt nạ trùng {giao / be_hon:.1%} diện tích mặt nạ nhỏ hơn")

def todo7_bai4_pose(L):
    """TODO-7 (Bài 4, pose 17 điểm, L = trái ảnh = số lẻ).
    - person không có skeleton nào;
    - điểm vừa occluded=1 vừa outside=1;
    - dưới 6 điểm Visible mà scope khác UNCERTAIN_SCOPE (khi còn mốc đầu 1–5);
    - L/R theo ảnh: x(7) < x(6) và x(13) < x(12). KHÔNG kiểm cổ tay: khoanh tay là hợp lệ.
    """
    ten = L["ten_lop"]
    for image_id, anns in L["anh"].items():
        for person in anns:
            if ten[person["category_id"]] != "person":
                continue
            person_id = person["id"]
            points = L["pose"].get(person_id)

            if not points:
                flag("oms", image_id, f"ann={person_id}", "thieu_pose", "cao", "Bài 4",
                     "person không có pose/skeleton")
                continue

            occ_out = [
                point_id for point_id, point in sorted(points.items())
                if point["occluded"] == "1" and point["outside"] == "1"
            ]
            if occ_out:
                flag("oms", image_id, f"ann={person_id}",
                     "pose_occ_out", "cao", "Bài 4",
                     f"pose point {', '.join(map(str, occ_out))} vừa occluded vừa outside")

            visible = [
                point_id for point_id, point in points.items()
                if point["x"] != "" and point["occluded"] == "0" and point["outside"] == "0"
            ]
            co_moc_dau = any(point_id in range(1, 6) for point_id in visible)
            co_scope = any(point.get("scope") == "UNCERTAIN_SCOPE" for point in points.values())
            if co_moc_dau and len(visible) < 6 and not co_scope:
                flag("oms", image_id, f"ann={person_id}", "pose_thieu_scope", "cao", "Bài 4",
                     f"chỉ có {len(visible)} điểm Visible mà scope không phải UNCERTAIN_SCOPE")

            p6, p7 = points.get(6), points.get(7)
            p12, p13 = points.get(12), points.get(13)
            dao_lr = False
            if (p6 and p7 and p6["x"] != "" and p7["x"] != ""
                    and p6["outside"] == "0" and p7["outside"] == "0"):
                dao_lr = dao_lr or float(p7["x"]) > float(p6["x"])
            if (p12 and p13 and p12["x"] != "" and p13["x"] != ""
                    and p12["outside"] == "0" and p13["outside"] == "0"):
                dao_lr = dao_lr or float(p13["x"]) > float(p12["x"])
            if dao_lr:
                flag("oms", image_id, f"ann={person_id}", "pose_dao_lr", "cao", "Bài 4",
                     "L/R đảo theo ảnh: kiểm vai 7/6 hoặc hông 13/12")

# =====================================================================
# TUỲ CHỌN (+)
# =====================================================================
def tuychon_danh_tinh_nang_cao(L):
    """(+) Bắt cả 'tran.thi.binh_...' (họ phổ biến, chữ thường), toạ độ không có chữ GPS,
    biển số kiểu 30A-512.34. Và đừng cờ 'GPS tắt' — không có toạ độ thì không lộ vị trí."""
    bt_ten_cb = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+")
    bt_gps_cb = re.compile(r"(?i)\bgps\b[^0-9-]{0,15}-?\d{1,3}\.\d+")
    ho_khong_dau = (r"(?:nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly|"
                    r"dinh|trinh|truong|doan|dao|cao|mai|ha|ta|luu|lam|phung|ton|thai|chu|quach)")
    ho_ro_slug = r"(?:nguyen|pham|hoang|huynh|phan|dang|bui|ngo|duong|trinh|truong|doan|phung)"
    ho_hoa = (r"(?:Nguyễn|Trần|Lê|Phạm|Hoàng|Huỳnh|Phan|Vũ|Võ|Đặng|Bùi|Đỗ|Hồ|Ngô|Dương|Lý|Đinh|Trịnh|Trương|Đoàn|"
              r"Nguyen|Tran|Le|Pham|Hoang|Huynh|Phan|Vu|Vo|Dang|Bui|Do|Ho|Ngo|Duong|Ly|Dinh|Trinh|Truong|Doan)")
    tu_ky_thuat = {"dms", "oms", "cab", "syn", "mp4", "png", "jpg", "jpeg", "csv", "json",
                   "clip", "test", "train", "xe", "cam", "camera", "den", "ghe", "anh", "video"}
    # Dạng slug trong tên file/ghi chú: tran.thi.binh, nguyen_van_a, pham-minh-tuan
    bt_ten_slug_3 = re.compile(rf"(?i)(?<![A-Za-z0-9]){ho_khong_dau}[._-][a-z]{{2,}}[._-][a-z]{{1,}}(?![A-Za-z0-9])")
    bt_ten_slug_2 = re.compile(rf"(?i)(?<![A-Za-z0-9]){ho_ro_slug}[._-]([a-z]{{2,}})(?![A-Za-z0-9])")
    # Dạng tên viết hoa có dấu cách trong ghi chú: Nguyễn Văn Nam, Trần Thị Bình
    bt_ten_hoa = re.compile(rf"(?<![A-Za-zÀ-ỹ0-9]){ho_hoa}(?:\s+[A-ZÀ-Ỹ][a-zà-ỹ]+){{1,3}}(?![A-Za-zÀ-ỹ0-9])")
    bt_toa_do = re.compile(r"(?<![\d.])(-?\d{1,3}\.\d{2,})\s*[,;\s]\s*(-?\d{1,3}\.\d{2,})(?![\d.])")
    bt_bien_so = re.compile(r"(?<![A-Za-z0-9])[1-9]\d[A-Za-z]{1,2}\d?[-\s]\d{3}(?:\.\d{2}|\d{1,2})(?![A-Za-z0-9])")

    def khop_ten_nc(txt):
        if bt_ten_cb.search(txt):
            return None
        for m in bt_ten_slug_3.finditer(txt):
            tokens = re.split(r"[._-]+", m.group(0).lower())
            if not any(t in tu_ky_thuat for t in tokens):
                return m.group(0)
        for m in bt_ten_slug_2.finditer(txt):
            if m.group(1).lower() not in tu_ky_thuat:
                return m.group(0)
        m = bt_ten_hoa.search(txt)
        if m:
            return m.group(0)
        return None

    def khop_toa_do_nc(txt):
        if bt_gps_cb.search(txt):
            return None
        for m in bt_toa_do.finditer(txt):
            lat, lon = float(m.group(1)), float(m.group(2))
            if abs(lat) <= 90 and abs(lon) <= 180:
                return m.group(0)
        return None

    for r in L["manifest"]:
        cot_ten, mau_ten = [], []
        cot_gps, mau_gps = [], []
        cot_bs, mau_bs = [], []
        for c in ("file", "ghi_chu"):
            txt = r[c]
            mt = khop_ten_nc(txt)
            if mt:
                cot_ten.append(c); mau_ten.append(mt)
            mg = khop_toa_do_nc(txt)
            if mg:
                cot_gps.append(c); mau_gps.append(mg)
            mb = bt_bien_so.search(txt)
            if mb:
                cot_bs.append(c); mau_bs.append(mb.group(0))
        if cot_ten:
            flag("hoso", r["file"], "+".join(cot_ten), "danh_tinh_ten_nang_cao", "cao", "Ô 2",
                 f"lộ tên (nâng cao): {', '.join(mau_ten)}")
        if cot_gps:
            flag("hoso", r["file"], "+".join(cot_gps), "danh_tinh_gps_nang_cao", "cao", "Ô 2",
                 f"lộ toạ độ không kèm chữ GPS: {', '.join(mau_gps)}")
        if cot_bs:
            flag("hoso", r["file"], "+".join(cot_bs), "danh_tinh_bien_so", "cao", "Ô 2",
                 f"lộ biển số xe: {', '.join(mau_bs)}")

def tuychon_dms_mar_kich_ban(L):
    """(+) MAR (môi trong 42/46, 44/48) cao >= 10 frame mà mouth không phải yawn; số sự kiện
    theo kich_ban.csv (cột su_kien_ky_vong) khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống)."""
    # Ngưỡng MAR: lô luyện cho thấy mouth=yawn ~1,0; closed ~0,05; talk ~0,16 -> chọn 0,5.
    NGUONG_MAR, DAI_TOI_THIEU = 0.5, 10
    for clip, frs in L["frames"].items():
        so_frame = [int(r["frame"]) for r in frs]
        gia_tri = [mar(diem_dung_duoc(L, clip, f)) for f in so_frame]
        cao = [m is not None and m > NGUONG_MAR and r["mouth"] != "yawn" for m, r in zip(gia_tri, frs)]
        for i0, i1 in runs(cao):
            if i1 - i0 + 1 >= DAI_TOI_THIEU:
                nhan = Counter(r["mouth"] for r in frs[i0:i1 + 1])
                flag("dms", clip, f"{so_frame[i0]}-{so_frame[i1]}", "mar_vs_nhan", "tb", "DMS",
                     f"MAR > {NGUONG_MAR} trong {i1-i0+1} frame (max {max(gia_tri[i0:i1+1]):.2f}) "
                     f"nhưng mouth={dict(nhan)} -> ngáp bị bỏ sót?")

    # Số sự kiện theo kịch bản. Chỉ xét clip đã có nhãn DMS (frames.csv).
    # Đếm sự kiện hợp lệ (bỏ end<start và quá ngắn — đã có cờ riêng) và đếm đoạn hành vi trong
    # nhãn frame. Chỉ cờ khi CẢ HAI lệch kịch bản: nếu nhãn frame khớp kịch bản thì lỗi là thiếu
    # sự kiện, đã được frame_thieu_su_kien báo.
    NHAN_SU_KIEN = {"eyes_closed": ("eye", "closed"), "yawn": ("mouth", "yawn"), "phone": ("gaze", "phone")}
    for r in L["manifest"]:
        kb = L["kich_ban"].get(r["scenario"])
        clip = os.path.splitext(r["file"])[0]
        if not kb or not r["scenario"].startswith("DMS") or clip not in L["frames"]:
            continue
        ky_vong = Counter()
        for phan in kb["su_kien_ky_vong"].split(";"):
            if "=" in phan:
                ten, n = phan.split("=")
                ky_vong[ten.strip()] = int(n)
        su_kien = Counter(e["event"] for e in L["events"].get(clip, [])
                          if int(e["end"]) - int(e["start"]) + 1 >= SO_FRAME_TOI_THIEU.get(e["event"], 1))
        frs = L["frames"][clip]
        doan = Counter({ten: sum(1 for a, b in runs([f[cot] == gt for f in frs])
                                 if b - a + 1 >= SO_FRAME_TOI_THIEU[ten])
                        for ten, (cot, gt) in NHAN_SU_KIEN.items()})
        lech = {k: (ky_vong[k], su_kien[k], doan[k]) for k in SU_KIEN
                if ky_vong[k] != su_kien[k] and ky_vong[k] != doan[k]}
        if lech:
            mo_ta = "; ".join(f"{k}: kỳ vọng {a}, đã gán {b}, nhãn frame thấy {c} đoạn"
                              for k, (a, b, c) in sorted(lech.items()))
            flag("dms", clip, "", "lech_kich_ban", "tb", "DMS", f"kịch bản {r['scenario']}: {mo_ta}")

def tuychon_oms_nang_cao(L):
    """(+) seat theo hông (trung điểm pose 12–13 nằm trong vùng ghế nào, so_do_ghe.json);
    belt=fastened mà hai vai không Visible; person nằm trong box child_seat nhưng khác seat;
    child_seat không có trẻ -> ứng viên 'ghế trống hay thiếu nhãn trẻ' (mức thấp, phải mở ảnh)."""
    ten = L["ten_lop"]
    for image_id, anns in L["anh"].items():
        persons = [a for a in anns if ten[a["category_id"]] == "person"]
        child_seats = [a for a in anns if ten[a["category_id"]] == "child_seat"]

        for person in persons:
            person_id = person["id"]
            at = person.get("attributes", {})
            points = L["pose"].get(person_id, {})

            p12, p13 = points.get(12), points.get(13)
            if (p12 and p13 and p12["x"] != "" and p13["x"] != ""
                    and p12["outside"] == "0" and p13["outside"] == "0"):
                x = (float(p12["x"]) + float(p13["x"])) / 2
                y = (float(p12["y"]) + float(p13["y"])) / 2
                ghe_theo_hong = None
                for seat, vung in L["vung_ghe"].items():
                    x1, y1, x2, y2 = vung
                    if x1 <= x <= x2 and y1 <= y <= y2:
                        ghe_theo_hong = seat
                        break
                if ghe_theo_hong and at.get("seat") != ghe_theo_hong:
                    flag("oms", image_id, f"ann={person_id}", "seat_theo_hong", "tb", "OMS nâng cao",
                         f"seat={at.get('seat')} nhưng trung điểm hông thuộc {ghe_theo_hong}")

            if points:
                p6, p7 = points.get(6), points.get(7)
                co_vai_visible = any(
                    p and p["x"] != "" and p["occluded"] == "0" and p["outside"] == "0"
                    for p in (p6, p7)
                )
                if at.get("belt") == "fastened" and not co_vai_visible:
                    flag("oms", image_id, f"ann={person_id}", "belt_khong_can_cu", "cao", "OMS nâng cao",
                         "belt=fastened nhưng cả hai vai không Visible")

            px, py, pw, ph = person["bbox"]
            person_cx, person_cy = px + pw / 2, py + ph / 2
            for seat_box in child_seats:
                sx, sy, sw, sh = seat_box["bbox"]
                if sx <= person_cx <= sx + sw and sy <= person_cy <= sy + sh:
                    child_seat = seat_box.get("attributes", {}).get("seat")
                    if at.get("age") == "child" and at.get("seat") != child_seat:
                        flag("oms", image_id,
                             f"ann={person_id};{seat_box['id']}",
                             "ghe_tre_lech", "cao", "OMS nâng cao",
                             f"trẻ nằm trong box ghế trẻ {seat_box['id']} nhưng seat khác {child_seat}")

        for seat_box in child_seats:
            child_seat = seat_box.get("attributes", {}).get("seat")
            co_tre = any(
                ten[p["category_id"]] == "person"
                and p.get("attributes", {}).get("age") == "child"
                and p.get("attributes", {}).get("seat") == child_seat
                for p in persons
            )
            if not co_tre:
                flag("oms", image_id,
                     f"ann={seat_box['id']}",
                     "ghe_tre_khong_tre", "thap", "OMS nâng cao",
                     f"ghế trẻ {child_seat or '?'} không có person age=child kèm theo")

def tuychon_bai3_vi_tri(L):
    """(+) điểm ngoài hộp mặt; skeleton nhảy > 10% bề rộng mặt giữa hai frame;
    thứ tự dọc mắt < mũi < miệng (mức thấp: mặt ngửa với camera táp-lô là hợp lệ)."""
    for clip, rows in L["frames"].items():
        ngoai_hop, nhay, thu_tu = [], [], []
        ngoai_ids = set()
        nhay_sk = set()
        thu_tu_ly_do = set()
        # Lưu trạng thái frame trước để phát hiện nhảy đột ngột (và tránh báo thêm frame hồi về bình thường)
        prev_fr = None
        prev_in_box = None
        prev_swapped = False
        prev_prev_in_box = {}
        prev_flagged_sk = set()
        for r in rows:
            fr = int(r["frame"])
            x1, y1 = float(r["face_x1"]), float(r["face_y1"])
            x2, y2 = float(r["face_x2"]), float(r["face_y2"])
            fw = x2 - x1
            d = diem_dung_duoc(L, clip, fr)
            # Kiểm tra có đang bị đảo trái/phải hay không để tránh nhầm đổi nhãn thành nhảy điểm
            swapped = False
            for trai, phai in (("mattrai", "matphai"), ("longmaytrai", "longmayphai")):
                xs_l = [d[i][0] for i in SKELETON[trai] if i in d]
                xs_r = [d[i][0] for i in SKELETON[phai] if i in d]
                if xs_l and xs_r and (sum(xs_l) / len(xs_l)) >= (sum(xs_r) / len(xs_r)):
                    swapped = True
            # 1. Điểm nằm ngoài hộp mặt
            in_box = {}
            oob_here = []
            for pid, (x, y) in d.items():
                if x1 <= x <= x2 and y1 <= y <= y2:
                    in_box[pid] = (x, y)
                else:
                    oob_here.append(str(pid))
            if oob_here:
                ngoai_hop.append(fr)
                ngoai_ids.update(oob_here)
            # 2. Skeleton nhảy > 10% bề rộng mặt giữa hai frame liên tiếp (bỏ qua biên đảo trái/phải và điểm ngoài hộp)
            cur_flagged_sk = set()
            if prev_fr is not None and fr == prev_fr + 1 and fw > 0 and not swapped and not prev_swapped:
                nguong = 0.10 * fw
                for sk, pids in SKELETON.items():
                    chung = [p for p in pids if p in in_box and p in prev_in_box]
                    if not chung:
                        continue
                    cx1 = sum(prev_in_box[p][0] for p in chung) / len(chung)
                    cy1 = sum(prev_in_box[p][1] for p in chung) / len(chung)
                    cx2 = sum(in_box[p][0] for p in chung) / len(chung)
                    cy2 = sum(in_box[p][1] for p in chung) / len(chung)
                    if math.hypot(cx2 - cx1, cy2 - cy1) > nguong:
                        # Nếu frame trước vừa bị nhảy 1 frame và frame này quay về gần vị trí f-2 thì không cờ lại
                        if sk in prev_flagged_sk and sk in prev_prev_in_box:
                            bx, by = prev_prev_in_box[sk]
                            if math.hypot(cx2 - bx, cy2 - by) <= nguong:
                                continue
                        cur_flagged_sk.add(sk)
                        nhay_sk.add(sk)
                        prev_prev_in_box[sk] = (cx1, cy1)
                if cur_flagged_sk:
                    nhay.append(fr)
            prev_fr, prev_in_box, prev_swapped = fr, in_box, swapped
            prev_flagged_sk = cur_flagged_sk
            # 3. Thứ tự dọc mắt < mũi < miệng (mức thấp)
            ym = [d[i][1] for i in SKELETON["mattrai"] + SKELETON["matphai"] if i in d]
            yn = [d[i][1] for i in SKELETON["songmui"] if i in d]
            yk = [d[i][1] for i in SKELETON["moingoai"] + SKELETON["moitrong"] if i in d]
            y_mat = sum(ym) / len(ym) if ym else None
            y_mui = sum(yn) / len(yn) if yn else None
            y_mieng = sum(yk) / len(yk) if yk else None
            bad_v = []
            if y_mat is not None and y_mui is not None and y_mat >= y_mui:
                bad_v.append("mat>=mui")
            if y_mui is not None and y_mieng is not None and y_mui >= y_mieng:
                bad_v.append("mui>=mieng")
            if y_mat is not None and y_mieng is not None and y_mat >= y_mieng:
                bad_v.append("mat>=mieng")
            if bad_v:
                thu_tu.append(fr)
                thu_tu_ly_do.update(bad_v)
        for s, e in gop_frame(ngoai_hop):
            flag("dms", clip, f"{s}-{e}", "diem_ngoai_hop", "tb", "Bài 3",
                 "điểm ngoài hộp mặt: " + ",".join(sorted(ngoai_ids, key=int)))
        for s, e in gop_frame(nhay):
            flag("dms", clip, f"{s}-{e}", "nhay_diem", "tb", "Bài 3",
                 "skeleton nhảy >10% bề rộng mặt: " + ",".join(sorted(nhay_sk)))
        for s, e in gop_frame(thu_tu):
            flag("dms", clip, f"{s}-{e}", "thu_tu_doc", "thap", "Bài 3",
                 "thứ tự dọc bất thường (cần mở ảnh, mặt ngửa có thể hợp lệ): " + ",".join(sorted(thu_tu_ly_do)))

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    L = nap_lo(a.lo)
    for fn in (hoso_danh_tinh_co_ban, dms_bang_su_kien, oms_bai1_co_ban,
               todo1_hoso_phieu, todo2_hoso_chia_tap_ma_tran, todo3_dms_su_kien_vs_frame, todo4_dms_ear,
               todo5_bai3_cau_truc, todo6_bai2_mat_na, todo7_bai4_pose,
               tuychon_danh_tinh_nang_cao, tuychon_dms_mar_kich_ban, tuychon_oms_nang_cao, tuychon_bai3_vi_tri):
        fn(L)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["phan", "doi_tuong", "vi_tri", "quy_tac", "muc", "bai", "chi_tiet"])
        w.writeheader(); w.writerows(FLAGS)
    c = Counter((x["phan"], x["quy_tac"]) for x in FLAGS)
    print(f"{len(FLAGS)} cờ -> {a.out}")
    for (p, q), n in sorted(c.items()):
        print(f"  {p:5s} {q:22s} {n}")

if __name__ == "__main__":
    main()
