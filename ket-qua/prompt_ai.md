# Quy tắc QC nhờ trợ lý AI viết · Day 23

- **Nhóm:** NhomTop1IT
- **Người thực hiện chính:** Thành viên C (`2A202603137` — Lê Đức Lượng)
- **Người kiểm chéo:** Thành viên B (`2A202603161` — Phạm Văn Hùng)
- **Quy tắc chọn thử nghiệm:** `todo5_bai3_cau_truc` — Kiểm tra cấu trúc Bài 3 (Facial Landmark 50): trùng `point_id`, thiếu skeleton, `occ_va_out`, và đảo trái/phải theo ảnh.

> *Cam kết quy định: Chỉ cung cấp schema tên cột, đoạn code và dòng tọa độ đã giả danh hóa; tuyệt đối không dán ảnh mặt, video hoặc dữ liệu ngoài bộ lab vào trợ lý AI.*

---

## 1. Prompt đủ 4 phần gửi cho trợ lý AI

1. **Dữ liệu vào (schema, cột, đơn vị):**
   ```text
   Dữ liệu đã được nạp vào dict L bởi nap_lo() trong src/kiem_cabin.py:
   - L["frames"]: dict clip -> list dòng từ dms/frames.csv (đã sắp theo int(frame)), mỗi dòng có cột clip, frame (số nguyên, 30 fps), face_x1..y2, eye, mouth, head, gaze, can_review.
   - L["diem"]: dict (clip, int(frame)) -> list dòng từ dms/face_points.csv, mỗi dòng có các cột: clip, frame, group, skeleton, point_id (chuỗi số "0".."49"), x, y (chuỗi số thực px hoặc "" khi outside=1), occluded ("0" hoặc "1"), outside ("0" hoặc "1").
   - Hằng số có sẵn từ src/cabin_chuan.py: SKELETON gồm 7 nhóm: longmaytrai (0..4), longmayphai (5..9), songmui (10..13), mattrai (14..21), matphai (22..29), moingoai (30..41), moitrong (42..49).
   - Hàm có sẵn: diem_dung_duoc(L, clip, frame) trả về dict point_id (int) -> (x, y) cho các điểm có x != "" và outside == "0"; gop_frame(frames, gap=1) gộp các frame liền nhau thành list [start, end] tính cả hai đầu.
   ```

2. **Quy tắc (chép chính xác từ guideline, không để AI tự đoán):**
   ```text
   Với mỗi (clip, frame) theo Bài 3 (Facial Landmark 50, trái/phải TÍNH THEO ẢNH):
   1. trung_point_id: trong cùng một group của (clip, frame), có point_id xuất hiện nhiều hơn 1 lần.
   2. thieu_skeleton: có skeleton trong 7 skeleton của SKELETON hoàn toàn không có dòng nào trong (clip, frame) đó. Lưu ý: nếu skeleton vẫn có dòng nhưng đánh dấu outside="1" (như môi đeo khẩu trang) thì KHÔNG phải thiếu skeleton.
   3. occ_va_out: có ít nhất 1 điểm mang đồng thời occluded == "1" và outside == "1". (Nếu chỉ outside == "1" và occluded == "0", hoặc chỉ occluded == "1" và outside == "0" thì hợp lệ.)
   4. dao_trai_phai: tính theo tọa độ ảnh (gốc x tăng từ trái sang phải). Chỉ xét các điểm dùng được từ diem_dung_duoc(L, clip, frame). Nếu cả hai bên đều có điểm dùng được mà trung bình x của mattrai (14..21) >= trung bình x của matphai (22..29), HOẶC trung bình x của longmaytrai (0..4) >= trung bình x của longmayphai (5..9) thì báo lỗi.
   Gộp các frame lỗi liền nhau theo từng (clip, quy_tac) bằng gop_frame() để xuất đoạn "start-end".
   ```

3. **Kết quả ra (định dạng report):**
   ```text
   Gọi hàm flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet) để xuất ra ket-qua/report_CAB-B01.csv:
   - phan = "dms"
   - doi_tuong = clip (ví dụ "cab_1002")
   - vi_tri = f"{start}-{end}" (tính cả hai đầu, khớp regex ^\d+(-\d+)?$)
   - quy_tac ∈ {"trung_point_id", "thieu_skeleton", "occ_va_out", "dao_trai_phai"} đúng theo docs/ma-quy-tac.md
   - muc = "cao"
   - bai = "Bài 3"
   - chi_tiet = mô tả ngắn gọn danh sách point_id / skeleton / cặp bị đảo.
   ```

4. **Ràng buộc kỹ thuật:**
   ```text
   Chỉ dùng thư viện chuẩn Python (collections.Counter, collections.defaultdict) và các hàm có sẵn trong kiem_cabin.py / cabin_chuan.py; không đọc ảnh hay video; không sửa các hàm khác trong file; tránh lỗi chia cho 0 khi một skeleton bị outside hoàn toàn.
   ```

---

## 2. Code AI sinh ra và phần nhóm đã kiểm tra / chỉnh sửa

### 2.1. Bản nháp AI viết
```python
def todo5_bai3_cau_truc_nhap(L):
    for (clip, fr), pts in L["diem"].items():
        # 1. Trùng point_id
        ids = [p["point_id"] for p in pts]
        if len(ids) != len(set(ids)):
            flag("dms", clip, str(fr), "trung_point_id", "cao", "Bài 3", "trùng point_id")
        # 2. Thiếu skeleton
        co = {p["skeleton"] for p in pts if p["x"] != ""}
        for sk in SKELETON:
            if sk not in co:
                flag("dms", clip, str(fr), "thieu_skeleton", "cao", "Bài 3", f"thiếu {sk}")
        # 3. Occluded + Outside
        if any(p["occluded"] == "1" and p["outside"] == "1" for p in pts):
            flag("dms", clip, str(fr), "occ_va_out", "cao", "Bài 3", "occ và out")
        # 4. Đảo trái/phải
        d = diem_dung_duoc(L, clip, fr)
        ml = sum(d[i][0] for i in SKELETON["mattrai"]) / 8
        mr = sum(d[i][0] for i in SKELETON["matphai"]) / 8
        if ml >= mr:
            flag("dms", clip, str(fr), "dao_trai_phai", "cao", "Bài 3", "đảo mắt")
```

### 2.2. Những chỗ nhóm phải sửa sau khi đọc kỹ và chạy thử
- **Chỗ sửa 1 — Lỗi báo nhầm `thieu_skeleton` khi đeo khẩu trang (`khau_trang_outside`):** Bản nháp lọc `if p["x"] != ""` khi kiểm tra `co`, khiến mọi frame đeo khẩu trang (môi đánh dấu `outside="1"`, `x=""`) đều bị báo nhầm là thiếu `moingoai`/`moitrong`. Đã sửa thành `co_sk = {p["skeleton"] for p in pts}` — chỉ báo thiếu khi skeleton hoàn toàn không có dòng nào.
- **Chỗ sửa 2 — Lỗi `KeyError` / thiếu kiểm tra lông mày ở `dao_trai_phai`:** Bản nháp truy cập trực tiếp `d[i][0]` và chia cứng cho `8` nên sẽ crash (`KeyError`) nếu có điểm `outside="1"`, đồng thời bỏ sót cặp `longmaytrai`/`longmayphai`. Đã sửa thành lọc `[d[i][0] for i in SKELETON[ten] if i in d]`, chỉ so sánh khi cả hai bên đều có điểm dùng được, và kiểm đủ cả mắt lẫn lông mày.
- **Chỗ sửa 3 — Không gộp đoạn bằng `gop_frame()` và duyệt sai nguồn frame:** Bản nháp gọi `flag()` rời rạc từng frame thay vì gộp đoạn `start-end` (gây phình report và dễ sinh cờ trùng), đồng thời duyệt `L["diem"]` nên bỏ lọt frame có mặt trong `frames.csv` nhưng mất toàn bộ dòng trong `face_points.csv`. Đã sửa sang duyệt theo `L["frames"].items()`, gom frame lỗi theo từng mã quy tắc rồi gộp bằng `gop_frame(fs)` xuất `f"{s}-{e}"`.
- **Chỗ sửa 4 — Kiểm tra `trung_point_id` theo từng `group`:** Đã sửa từ kiểm tra chung toàn frame sang đếm theo `dem_theo_nhom[p.get("group", "")][p["point_id"]]` đúng theo đặc tả `Point ID lặp trong group` và bổ sung liệt kê cụ thể `point_id` / `skeleton` trong cột `chi_tiet` để hỗ trợ kiểm tay.

---

## 3. Kết quả thử trước khi tin (5 ca SAI cố ý · 5 ca ĐÚNG)

Tất cả 10 ca thử dưới đây sử dụng dữ liệu tọa độ giả danh hóa (`syn_bad_01..05`, `syn_ok_01..05`) và chạy trực tiếp hàm `todo5_bai3_cau_truc(L)` trong `src/kiem_cabin.py`.

### 3.1. Bộ thử 5 ca SAI cố ý (kỳ vọng: ra đủ **5/5 cờ**)
| STT | Mô tả dữ liệu đầu vào (đã giả danh hóa) | Kỳ vọng (`quy_tac`, `vi_tri`) | Kết quả script chạy thực tế | Đạt? |
| ---: | --- | --- | --- | --- |
| 1 | `syn_bad_01`, frame `10-12`, group `F1`, skeleton `mattrai`: lặp `point_id=20` hai lần (thay `21` bằng `20`) | `trung_point_id`, `10-12` | `1 cờ`: `trung_point_id`, `10-12`, `lặp point_id: 20` | Đạt |
| 2 | `syn_bad_02`, frame `20-25`: xóa toàn bộ 5 dòng của skeleton `longmayphai` (`point_id` 5..9) | `thieu_skeleton`, `20-25` | `1 cờ`: `thieu_skeleton`, `20-25`, `thiếu skeleton: longmayphai` | Đạt |
| 3 | `syn_bad_03`, frame `30-32`: điểm `point_id=33` (`moingoai`) mang đồng thời `occluded=1` và `outside=1` | `occ_va_out`, `30-32` | `1 cờ`: `occ_va_out`, `30-32`, `điểm vừa occluded vừa outside: 33` | Đạt |
| 4 | `syn_bad_04`, frame `40-44`: đảo tọa độ `x` của `mattrai` (~700 px) > `matphai` (~580 px) | `dao_trai_phai`, `40-44` | `1 cờ`: `dao_trai_phai`, `40-44`, `đảo trái/phải theo ảnh: mattrai>=matphai` | Đạt |
| 5 | `syn_bad_05`, frame `50-52`: hai mắt đúng nhưng đảo `x` của `longmaytrai` (~705 px) > `longmayphai` (~575 px) | `dao_trai_phai`, `50-52` | `1 cờ`: `dao_trai_phai`, `50-52`, `đảo trái/phải theo ảnh: longmaytrai>=longmayphai` | Đạt |

- **Tổng số cờ sinh ra trên 5 ca sai:** `5 / 5` (100% đúng mã quy tắc và đúng khoảng frame).

### 3.2. Bộ thử 5 ca ĐÚNG đối chứng (kỳ vọng: ra **0/5 cờ**)
| STT | Mô tả dữ liệu hợp lệ (gồm cả ca biên dễ cờ nhầm) | Kỳ vọng | Kết quả script chạy thực tế | Đạt? |
| ---: | --- | --- | --- | --- |
| 1 | `syn_ok_01`, frame `0-4`: đủ 7 skeleton, 50 điểm `0..49`, `occluded=0`, `outside=0`, trái ảnh < phải ảnh | `0 cờ` | `0 cờ` (`[]`) | Đạt |
| 2 | `syn_ok_02`, frame `0-4`: đeo khẩu trang — 20 điểm `moingoai`/`moitrong` có `x=""`, `y=""`, `occluded=0`, `outside=1` | `0 cờ` | `0 cờ` (`[]`) | Đạt |
| 3 | `syn_ok_03`, frame `0-4`: che khuất một phần — điểm `14..17` có tọa độ hợp lệ, `occluded=1`, `outside=0` | `0 cờ` | `0 cờ` (`[]`) | Đạt |
| 4 | `syn_ok_04`, frame `0-4`: toàn bộ `matphai` (22..29) đánh dấu `outside=1`, `x=""`, `y=""` (kiểm tránh crash chia 0 và không báo nhầm thiếu skeleton) | `0 cờ` | `0 cờ` (`[]`) | Đạt |
| 5 | `syn_ok_05`, frame `0-4`: đầu xoay nhẹ sang trái ảnh (`mean_x` hai mắt gần nhau: 595 vs 640 px) nhưng vẫn đúng `trái < phải` | `0 cờ` | `0 cờ` (`[]`) | Đạt |

- **Tổng số cờ sinh ra trên 5 ca đúng:** `0 / 5` (đạt yêu cầu bằng `0`).

---

## 4. Kết luận
- Sau khi sửa 4 lỗi từ bản nháp AI và kiểm chứng trên bộ 5 sai / 5 đúng (đạt `5/5` và `0/5`), hàm `todo5_bai3_cau_truc` đã được tích hợp vào `src/kiem_cabin.py` và chạy thử trên lô luyện `luyen/CAB-L01` bằng `src/cham_report.py`:
  - `dao_trai_phai`: **1/1** (`cab_9002`, `160-190`)
  - `trung_point_id`: **1/1** (`cab_9003`, `40-49`)
  - `occ_va_out`: **1/1** (`cab_9003`, `300-310`)
  - Ca hợp lệ đối chứng `khau_trang_outside` (`CAB-L01-012`, `cab_9004`): **0 cờ nhầm**.
  - Kết quả phần cấu trúc Bài 3 trên `luyen/CAB-L01`: **Recall 100% (3/3), Precision 100% (3/3)**.
- Khi chạy trên lô chấm `lo/CAB-B01`, hàm bắt được 4 cờ mức `cao` (`cab_1002` `30-60` `dao_trai_phai`, `cab_1005` `200-209` `trung_point_id`, `cab_1006` `20-80` `thieu_skeleton`, `cab_1006` `220-230` `occ_va_out`), và toàn bộ 4 cờ đã được xác nhận bằng `src/xem.py dms` là lỗi thật.
