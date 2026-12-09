# Báo cáo cá nhân · Day 23

- **MSSV:** `2A202603137`
- **Họ và tên:** Lê Đức Lượng
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên C — DMS Bài 3 (Facial Landmark 50) & Quy tắc nhờ AI

## Phần việc và bằng chứng

1. **Quy tắc Bài 3 đã cài đặt (`src/kiem_cabin.py` — nhánh `feat/c-bai3-ai`):**
   - **Bắt buộc (`todo5_bai3_cau_truc`):** Kiểm tra trùng `point_id` trong cùng `group` (`trung_point_id`), thiếu trọn bộ skeleton trong `SKELETON` (`thieu_skeleton`), điểm mang đồng thời `occluded=1` và `outside=1` (`occ_va_out`), và đảo trái/phải theo ảnh cho cả mắt (`mattrai` 14–21 vs `matphai` 22–29) lẫn lông mày (`longmaytrai` 0–4 vs `longmayphai` 5–9) (`dao_trai_phai`); gộp các frame liền nhau bằng `gop_frame()`.
   - **Điểm cộng (`tuychon_bai3_vi_tri`):** Kiểm tra điểm dùng được nằm ngoài hộp mặt `face_x1..y2` (`diem_ngoai_hop`), skeleton nhảy > 10% bề rộng mặt giữa 2 frame liền kề có lọc biên đảo trái/phải, điểm ngoài hộp và frame hồi về (`nhay_diem`), và thứ tự dọc `y(mắt) < y(mũi) < y(miệng)` mức `thap` (`thu_tu_doc`).
   - **Kết quả trên `luyen/CAB-L01` (`src/cham_report.py`):**
     - Phần bắt buộc Bài 3: **3/3 đúng** (`dao_trai_phai` `cab_9002` `160-190`, `trung_point_id` `cab_9003` `40-49`, `occ_va_out` `cab_9003` `300-310`), **0 cờ nhầm** trên ca hợp lệ `khau_trang_outside` (`CAB-L01-012`).
     - Phần điểm cộng Bài 3: **2/2 đúng** (`nhay_diem` `cab_9001` `150-150`, `diem_ngoai_hop` `cab_9004` `260-260`), **0 cờ nhầm**.
2. **Quy tắc nhờ AI viết (`ket-qua/prompt_ai.md`):**
   - Viết prompt đủ 4 phần bám guideline Bài 3 (chỉ dùng schema, tên cột và tọa độ giả danh hóa, không dán ảnh/video).
   - Rà soát và sửa 4 lỗi từ bản nháp AI (cờ nhầm `thieu_skeleton` khi đeo khẩu trang, `KeyError` & bỏ sót lông mày ở `dao_trai_phai`, chưa gộp đoạn bằng `gop_frame()`, kiểm trùng `point_id` chưa tách theo `group`).
   - Thiết kế và chạy kiểm thử thực tế trên dữ liệu giả danh hóa: **5/5 ca SAI cố ý** ra đủ 5 cờ đúng mã và khoảng frame; **5/5 ca ĐÚNG đối chứng** ra **0/5 cờ**.
3. **Xác nhận bằng mắt trên `lo/CAB-B01` & kiểm chéo:**
   - Đã mở toàn bộ **7 cờ Bài 3** bằng `python src/xem.py dms lo/CAB-B01 <clip> <frame>`, lưu ảnh bằng chứng trong `ket-qua/issue/` và gửi bảng dòng chi tiết cho Thành viên E tổng hợp vào `ket-qua/issue_list.csv`:
     - `cab_1002` `30-60` (`dao_trai_phai`, `loi_that`) — `ket-qua/issue/C_dms_cab_1002_f45_dao_trai_phai.png`
     - `cab_1005` `200-209` (`trung_point_id`, `loi_that`) — `ket-qua/issue/C_dms_cab_1005_f205_trung_point_id.png`
     - `cab_1006` `20-80` (`thieu_skeleton`, `loi_that`) — `ket-qua/issue/C_dms_cab_1006_f50_thieu_skeleton.png`
     - `cab_1006` `220-230` (`occ_va_out`, `loi_that`) — `ket-qua/issue/C_dms_cab_1006_f225_occ_va_out.png`
     - `cab_1001` `180-180` (`nhay_diem`, `loi_that`) — `ket-qua/issue/C_dms_cab_1001_f180_nhay_diem.png`
     - `cab_1007` `90-90` (`diem_ngoai_hop`, `loi_that`) — `ket-qua/issue/C_dms_cab_1007_f90_diem_ngoai_hop.png`
     - `cab_1006` `122-188` (`thu_tu_doc`, `hop_le`) — `ket-qua/issue/C_dms_cab_1006_f150_thu_tu_doc.png`
   - **Kiểm chéo phần OMS của Thành viên D (`2A202603121` — Trịnh Xuân Toàn, nhánh `feat/d-oms` commit `545a8ed`):** Đã kiểm tra code `todo6_bai2_mat_na`, `todo7_bai4_pose`, `tuychon_oms_nang_cao` trên `luyen/CAB-L01` (đạt 7/7 bắt buộc và 3/3 điểm cộng OMS) và mở ảnh `xem_oms_*.png` trên `lo/CAB-B01`, qua đó phát hiện và gửi feedback sửa lỗi logic `belt_khong_can_cu` (cờ nhầm ảnh 31 `ann=206` do không loại trường hợp `points` rỗng và dùng `all` thay vì `any`) cùng 3 dòng kết luận/hướng sửa chưa đúng trong `issue_list.csv` (ảnh 31, 33, 38).

## Điều rút ra

- **Một cờ Bài 3 bắt buộc phải kiểm tay bằng mắt (`cab_1006`, `122-188`, `thu_tu_doc`):** Quy tắc thứ tự dọc báo `mat>=mui` trên đoạn 67 frame của `cab_1006`. Nếu sửa hàng loạt theo report sẽ phá hỏng dữ liệu đúng. Khi mở ảnh frame 150 (`C_dms_cab_1006_f150_thu_tu_doc.png`) và đối chiếu `manifest.csv`, thấy đây là kịch bản `DMS-06` (camera đặt ở `taplo` nhìn từ dưới lên, `head=up` khi tài xế ngẩng đầu nhìn trần) nên tọa độ `y` trung bình sống mũi cao hơn mắt là **hợp lệ** → quyết định giữ nguyên (`hop_le`).
- **Điểm dễ sai của code AI sinh ra và cách xử lý:** AI rất dễ lọc `x != ""` khi đếm skeleton hiện diện (làm cờ nhầm toàn bộ frame đeo khẩu trang có môi `outside=1`) và dễ quên loại điểm ngoài hộp mặt / biên đảo trái-phải khi tính `nhay_diem`. Cách xử lý là luôn đối chiếu guideline gốc và bắt buộc chạy bộ test 5 ca sai / 5 ca đúng có chứa ca biên (`khau_trang_outside`, mắt bị `outside=1` hoàn toàn) trước khi tin code AI.
- **Một lỗi Bài 3 script có thể bỏ lọt:** Các điểm landmark bị đặt lệch nhẹ vài pixel (ví dụ đặt trượt ra khỏi khóe mắt hoặc viền môi nhưng vẫn nằm trong hộp mặt, không nhảy quá 10% bề rộng mặt và không đảo trái/phải) sẽ không bị các quy tắc hình học phát hiện — cần kết hợp kiểm mẫu ngẫu nhiên ngoài cờ bằng `xem.py dms` để phát hiện.

## Số liệu bàn giao chung sau tích hợp

Bản tích hợp A–D trên nhánh `feat/e-qa-report` tại `53af719` có **71 cờ: 29 hồ sơ, 19 DMS, 23 OMS, trong đó 14 OMS mức cao**. Danh sách có **46 issue hiệu lực**, khớp 46/46 và phủ 14/14 OMS cao; I-046 đã rút, không đánh lại các mã còn lại. Lô luyện bắt buộc P=92,86%, R=100%; 8/8 tests sẵn có PASS. Đây là số liệu chung do E tái tạo và tổng hợp; các chỉ số riêng của từng nhánh nêu ở trên là lịch sử phát triển, không phải report nộp cuối.

Bùi Văn Thắng đã kiểm 10 ảnh OMS ngoài cờ, không phát hiện lỗi; D đã kiểm chéo Ô 4 của E và xác nhận hoàn tất theo thông báo của Bùi Văn Thắng. Nguồn ghi nhận: `ket-qua/qa/cross_review_D.json`. Bàn giao nhóm trưởng tích hợp và nộp hồ sơ; mỗi thành viên tự nộp Ô 5 và URL fork trên LMS.
