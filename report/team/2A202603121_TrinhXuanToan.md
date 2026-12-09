# Báo cáo cá nhân · Day 23

- **MSSV:** `2A202603121`
- **Họ và tên:** `Trinh Xuan Toan`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên D — OMS (Bài 1, Bài 2 Mặt nạ dây, Bài 4 Pose)

## Phần việc và bằng chứng

1. **Quy tắc OMS đã cài đặt (`src/kiem_cabin.py`):**
   - `todo6_bai2_mat_na`: kiểm thiếu mặt nạ dây chéo, cổ tay Visible nằm trong mặt nạ dây chéo, hai mặt nạ trùng > 30% (`thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`).
   - `todo7_bai4_pose`: kiểm thiếu pose, `occ_va_out`, thiếu `UNCERTAIN_SCOPE` khi `< 6` điểm Visible còn mốc đầu, đảo trái/phải vai và hông theo ảnh (`thieu_pose`, `pose_occ_out`, `pose_thieu_scope`, `pose_dao_lr`).
   - *(Nếu làm điểm cộng)* `tuychon_oms_nang_cao` (`seat_theo_hong`, `belt_khong_can_cu`, `ghe_tre_lech`, `ghe_tre_khong_tre`).
   - Kết quả trên `luyen/CAB-L01`: sau TODO-6/7, mã pose trái/phải bắt đúng 1/1 ca, thiếu scope bắt đúng 1/1, dây che tay bắt đúng 1/1 và thiếu dây bắt đúng 1/1; phần điểm cộng bắt đúng 3/5 quy tắc OMS.
   - Đã chạy `python -m unittest discover tests`: 8 test đang pass.
2. **Xác nhận ảnh OMS mức `cao` trên `lo/CAB-B01`:**
   - Mở ảnh bằng `xem.py oms` để xác nhận các cờ OMS mức `cao` (phối hợp với Thành viên E đạt 100% cờ OMS mức `cao`).
   - Đã chạy script tạo `ket-qua/report_CAB-B01.csv`: tổng 85 cờ, trong đó 15 cờ OMS mức `cao`.
   - Đã tạo ảnh xác nhận tại `ket-qua/issue/xem_oms_*.png`; các issue OMS mức cao được ghi vào `ket-qua/issue_list.csv`.
3. **Kiểm chéo:**
   - Đã phối hợp Thành viên E rà mã quy tắc và vị trí `image_id`/`ann` trong report với ảnh đã tạo.

## Điều rút ra

- **Một ca OMS cần mở ảnh mới quyết định được:** Cờ `mat_na_phu_tay` tại ảnh 21, `ann=146;145`, và cờ pose/ghế tại các ảnh 23, 28, 31.
- **Cách xác nhận và xử lý:** Dùng ảnh `xem.py oms` để kiểm polygon dây, điểm Visible và vị trí pose trước khi chốt lỗi thật/hợp lệ.
- **Một lỗi OMS có thể bị script bỏ lọt:** Box hoặc pose thiếu hẳn, box lỏng không nằm trong quy tắc hiện tại, hoặc trẻ/child_seat cần đối chiếu trực tiếp ảnh.
