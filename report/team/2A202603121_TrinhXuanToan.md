# Báo cáo cá nhân · Day 23

- **MSSV:** `2A202603121`
- **Họ và tên:** `Trinh Xuan Toan`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên D — OMS (Bài 1, Bài 2 Mặt nạ dây, Bài 4 Pose)

## Phần việc và bằng chứng

1. **Quy tắc OMS đã cài đặt (`src/kiem_cabin.py`):**
   - `todo6_bai2_mat_na`: kiểm thiếu mặt nạ dây chéo (`thieu_mat_na`), cổ tay `10`/`11` Visible nằm trong mặt nạ dây chéo (`mat_na_phu_tay`, tránh bắn trùng khi cả 2 cổ tay chạm cùng mask), hai mặt nạ trùng > 30% (`mat_na_trung`).
   - `todo7_bai4_pose`: kiểm thiếu pose (`thieu_pose`), điểm vừa `occluded=1` vừa `outside=1` (`pose_occ_out`, gom 1 cờ/người), `< 6` điểm Visible khi còn mốc đầu `1–5` mà thiếu `UNCERTAIN_SCOPE` (`pose_thieu_scope`), đảo trái/phải vai `7/6` và hông `13/12` theo ảnh có kiểm `outside == "0"` (`pose_dao_lr`).
   - *(Điểm cộng)* `tuychon_oms_nang_cao`: `seat_theo_hong`, `belt_khong_can_cu` (chỉ kiểm khi có pose và cả hai vai `6, 7` không Visible), `ghe_tre_lech`, `ghe_tre_khong_tre`.
   - Kết quả trên `luyen/CAB-L01`: bắt đúng **7/7** lỗi OMS bắt buộc (`trung_ghe`, `tre_ghe_lai`, `thieu_thuoc_tinh`, `that_day_khong_mask`, `mask_phu_tay`, `pose_dao_lr`, `pose_thieu_scope`) và **3/3 (100%)** lỗi điểm cộng OMS (`belt_doan`, `seat_theo_dau`, `thieu_tre`; 2 lỗi điểm cộng còn lại trong 5 lỗi toàn bộ là phần Bài 3 của thành viên C).
   - Đã chạy `python -m unittest discover tests`: **8/8** test pass.
2. **Xác nhận ảnh OMS mức `cao` trên `lo/CAB-B01`:**
   - Sau khi sửa lỗi logic `belt_khong_can_cu` (hết cờ nhầm `oms_0031` `ann=206`), chạy lại script tạo `ket-qua/report_CAB-B01.csv`: tổng **84 cờ** (riêng nhánh D chưa tích hợp A–C), trong đó có **14 cờ OMS mức `cao`**.
   - Đã mở toàn bộ 13 ảnh cắt bằng `xem.py oms` tại `ket-qua/issue/xem_oms_*.png`, đối chiếu và cập nhật bằng chứng mắt nhìn cụ thể cho **14/14 (100%)** cờ OMS mức `cao` (`I-001`–`I-014`) trong `ket-qua/issue_list.csv`.
3. **Kiểm chéo:**
   - Đã tiếp nhận và khắc phục đầy đủ góp ý review chéo (sửa `belt_khong_can_cu` và 4 kiểm tra biên/trùng trong `src/kiem_cabin.py`, sửa hướng xử lý `I-007`, `I-008`, loại bỏ cờ nhầm ở `oms_0031` `ann=206`, chuẩn hóa lại số liệu `3/3` điểm cộng OMS).
   - Phối hợp Thành viên E (nhánh `feat/e-qa-report`) cập nhật `issue_list.csv` (`I-033`–`I-047` cũ), kiểm tra mẫu OMS ngoài cờ và hoàn thiện kiểm chéo Ô 4 `report/team/group_report.md`.

## Điều rút ra

- **Cờ cùng mã quy tắc nhưng cách sửa khác nhau hoàn toàn khi mở ảnh:** Cùng bị báo `thieu_mat_na`, nhưng ở `oms_0038` (`ann=246`, `I-008`) dây `#247 diagonal S3` đã có sẵn — nguyên nhân gốc là đầu nghiêng sang `S4` làm gán nhầm `seat=S4` (phải sửa `seat` về `S3`); còn ở `oms_0033` (`ann=219`, `I-007`) ngực bị che kín nên không thể gắn `belt=fastened` (phải sửa `belt` về `unknown`, cùng gốc với `I-014`).
- **Tầm quan trọng của kiểm điều kiện biên khi thiếu dữ liệu:** Trên `oms_0031` (`ann=206`), ảnh có rõ dây `#207`/`#208` ở `S3` nhưng thiếu pose (`points == {}`). Việc dùng `all(...)` mà không kiểm `if points:` đã gây cờ nhầm `belt_khong_can_cu`.
- **Một lỗi OMS có thể bị script bỏ lọt:** Box hoặc pose thiếu hẳn, box ôm lỏng không vi phạm quy tắc hình học, hoặc trạng thái trẻ/ghế trẻ em ở các ảnh ngoài cờ cần mở ảnh trực tiếp để kiểm chứng.

## Số liệu bàn giao chung sau tích hợp

Bản tích hợp A–D trên nhánh `feat/e-qa-report` tại `53af719` có **71 cờ: 29 hồ sơ, 19 DMS, 23 OMS, trong đó 14 OMS mức cao**. Danh sách có **46 issue hiệu lực**, khớp 46/46 và phủ 14/14 OMS cao; I-046 đã rút, không đánh lại các mã còn lại. Lô luyện bắt buộc P=92,86%, R=100%; 8/8 tests sẵn có PASS. Đây là số liệu chung do E tái tạo và tổng hợp; các chỉ số riêng của từng nhánh nêu ở trên là lịch sử phát triển, không phải report nộp cuối.

Bùi Văn Thắng đã kiểm 10 ảnh OMS ngoài cờ, không phát hiện lỗi; D đã kiểm chéo Ô 4 của E và xác nhận hoàn tất theo thông báo của Bùi Văn Thắng. Nguồn ghi nhận: `ket-qua/qa/cross_review_D.json`. Bàn giao nhóm trưởng tích hợp và nộp hồ sơ; mỗi thành viên tự nộp Ô 5 và URL fork trên LMS.
