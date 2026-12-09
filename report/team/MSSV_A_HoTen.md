<!-- HƯỚNG DẪN: Điền đầy đủ thông tin, sau đó đổi tên file này thành <MSSV>_<HoTen>.md (ví dụ: 23001234_NguyenVanA.md) trước khi nộp. Xóa dòng chú thích này khi xong. -->
# Báo cáo cá nhân · Day 23

- **MSSV:** `<MSSV_A>`
- **Họ và tên:** `<Họ tên A>`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên A — Nhóm trưởng · Hồ sơ & Tích hợp Git

## Phần việc và bằng chứng

1. **Thiết lập & tích hợp script:**
   - Quản lý fork public, phân công trong `TEAM.md` và `HUONG_DAN_THANH_VIEN.md`, review & merge code từ các thành viên vào `src/kiem_cabin.py`.
   - Chạy xuất bản cuối `ket-qua/report_CAB-B01.csv` (ghi tổng số cờ: `...`) và kiểm tra `python -m unittest discover tests`.
2. **Quy tắc Hồ sơ đã cài đặt (`src/kiem_cabin.py`):**
   - `todo1_hoso_phieu` (`thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le`) và đã bỏ lời gọi `hoso_thieu_phieu_co_ban` trong `main()`.
   - `todo2_hoso_chia_tap_ma_tran` (`synth_trong_test`, `ro_ri_nguoi`, `o_thieu`).
   - *(Nếu làm điểm cộng)* `tuychon_danh_tinh_nang_cao` (`danh_tinh_ten_nang_cao`, `danh_tinh_gps_nang_cao`, `danh_tinh_bien_so`).
   - Kết quả chấm trên `luyen/CAB-L01`: Recall bắt buộc = `...%`, Precision bắt buộc = `...%`.
3. **Kiểm tay & kiểm chéo:**
   - Các cờ Hồ sơ đã xác nhận trong `ket-qua/issue_list.csv`: `<liệt kê mã I-xxx, tên bảng và khóa dòng đã kiểm>`.
   - Đã kiểm chéo phần DMS (sự kiện & EAR) của Thành viên B: `<ghi 1 câu bằng chứng kiểm chéo>`.

## Điều rút ra

- **Một cờ cần kiểm tay / dễ cờ nhầm đã gặp:** `<Ví dụ: phân biệt synthetic không cần phiếu đồng ý vs clip real thiếu phiếu; hoặc chuỗi "GPS tắt" không phải lộ tọa độ...>`
- **Cách xác nhận và hướng xử lý:** `<Mô tả cách đối chiếu bảng manifest.csv / phieu_dong_y.csv và đề xuất xử lý trước khi Release lô>`
- **Một lỗi có thể bị script bỏ lọt:** `<Mô tả ngắn gọn và cách kiểm soát bằng quy trình kiểm tay>`
