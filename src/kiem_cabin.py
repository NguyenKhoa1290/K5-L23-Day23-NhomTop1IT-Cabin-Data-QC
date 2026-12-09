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
    """Video Day 23 · chặng 2: check_danh_tinh.py. Chỉ bắt dạng Ho_Ten và chữ GPS."""
    bt = re.compile(r"[A-Z][a-z]+_[A-Z][a-z]+|GPS|gps")
    for r in L["manifest"]:
        if bt.search(r["file"] + " " + r["ghi_chu"]):
            flag("hoso", r["file"], "file+ghi_chu", "danh_tinh", "cao", "Ô 2", "DANH TINH")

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
    pass

def todo2_hoso_chia_tap_ma_tran(L):
    """TODO-2 (Ô 1, Ô 3).
    a) chia_tap.csv: synthetic không được nằm ở test; một person_id không được có clip ở cả train và test
       (báo doi_tuong = person_id).
    b) Ma trận phủ: đếm clip THẬT theo (phu_kien của người, light). Phụ kiện lấy từ nguoi_tham_gia.csv
       qua person_id. Ô nào < muc_tieu.json["muc_tieu_moi_o"] -> flag("hoso", "ma_tran", "kinh|ham", "o_thieu", ...).
    """
    pass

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
    pass

def todo4_dms_ear(L):
    """TODO-4 (DMS × Bài 3). EAR đối chiếu nhãn eye — NGƯỠNG THEO TỪNG CLIP.
    - EAR mỗi mắt: ear_mat(diem, "mattrai") / ear_mat(diem, "matphai") (6 trên 8 điểm, xem cabin_chuan).
    - Mức "mắt mở" của clip = trung vị EAR ở các frame eye=open của chính clip đó.
    - Cờ đoạn >= 5 frame: eye=open mà EAR < 45% mức mở (mỗi mắt xét riêng).
    Đừng dùng một ngưỡng chung 0,2 cho mọi người: thử rồi xem clip đeo kính trong lô luyện.
    Mỗi cờ là câu hỏi: nhãn sai (mắt nhắm thật) hay điểm Bài 3 sai (lóa kính)? -> mở video.
    """
    pass

def todo5_bai3_cau_truc(L):
    """TODO-5 (Bài 3, Facial Landmark 50). Với mỗi (clip, frame):
    - Point ID lặp trong group; skeleton thiếu hẳn (mọi điểm của skeleton không có dòng nào);
    - điểm vừa occluded=1 vừa outside=1;
    - trái/phải THEO ẢNH: trung bình x của mattrai (14–21) phải nhỏ hơn matphai (22–29);
      longmaytrai (0–4) nhỏ hơn longmayphai (5–9).
    Gộp các frame liền nhau bằng gop_frame() để báo theo đoạn.
    """
    pass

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
    pass

def tuychon_dms_mar_kich_ban(L):
    """(+) MAR (môi trong 42/46, 44/48) cao >= 10 frame mà mouth không phải yawn; số sự kiện
    theo kich_ban.csv (cột su_kien_ky_vong) khác số sự kiện đã gán -> cờ cấp clip (vi_tri trống)."""
    pass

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
    pass

# =====================================================================
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lo"); ap.add_argument("--out", default="report.csv")
    a = ap.parse_args()
    L = nap_lo(a.lo)
    for fn in (hoso_danh_tinh_co_ban, hoso_thieu_phieu_co_ban, dms_bang_su_kien, oms_bai1_co_ban,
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
