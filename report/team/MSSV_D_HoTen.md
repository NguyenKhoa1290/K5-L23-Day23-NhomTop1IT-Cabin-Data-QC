<!-- HƯỚNG DẪN: Điền đầy đủ thông tin, sau đó đổi tên file này thành <MSSV>_<HoTen>.md (ví dụ: 23001237_PhamVanD.md) trước khi nộp. Xóa dòng chú thích này khi xong. -->
# Báo cáo cá nhân · Day 23

- **MSSV:** `<MSSV_D>`
- **Họ và tên:** `<Họ tên D>`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên D — OMS (Bài 1, Bài 2 Mặt nạ dây, Bài 4 Pose)

## Phần việc và bằng chứng

1. **Quy tắc OMS đã cài đặt (`src/kiem_cabin.py`):**
   - `todo6_bai2_mat_na`: kiểm thiếu mặt nạ dây chéo, cổ tay Visible nằm trong mặt nạ dây chéo, hai mặt nạ trùng > 30% (`thieu_mat_na`, `mat_na_phu_tay`, `mat_na_trung`).
   - `todo7_bai4_pose`: kiểm thiếu pose, `occ_va_out`, thiếu `UNCERTAIN_SCOPE` khi `< 6` điểm Visible còn mốc đầu, đảo trái/phải vai và hông theo ảnh (`thieu_pose`, `pose_occ_out`, `pose_thieu_scope`, `pose_dao_lr`).
   - *(Nếu làm điểm cộng)* `tuychon_oms_nang_cao` (`seat_theo_hong`, `belt_khong_can_cu`, `ghe_tre_lech`, `ghe_tre_khong_tre`).
   - Kết quả trên `luyen/CAB-L01`: `<ghi số lỗi tìm đúng / báo nhầm của nhóm OMS>`.
2. **Xác nhận ảnh OMS mức `cao` trên `lo/CAB-B01`:**
   - Mở ảnh bằng `xem.py oms` để xác nhận các cờ OMS mức `cao` (phối hợp với Thành viên E đạt 100% cờ OMS mức `cao`).
   - Các issue đã lập trong `ket-qua/issue_list.csv`: `<liệt kê mã I-xxx và ảnh cắt trong ket-qua/issue/>`.
3. **Kiểm chéo:**
   - Đã kiểm chéo bảng tổng hợp `issue_list.csv` và `report/team/group_report.md` của Thành viên E: `<ghi 1 câu bằng chứng kiểm chéo>`.

## Điều rút ra

- **Một ca OMS cần mở ảnh mới quyết định được (ví dụ: khoanh tay, trẻ ngồi chung ghế người lớn, mặt nạ phủ tay hay góc camera trần khác Day 22):** `<Mô tả cụ thể mã issue I-xxx, image_id, ann>`
- **Cách xác nhận và xử lý:** `<Giải thích dựa trên ảnh xem.py oms và điều khoản guideline Day 22>`
- **Một lỗi OMS có thể bị script bỏ lọt:** `<Ví dụ: bỏ sót người/vật thể không vẽ box hoặc vẽ box lỏng>`
