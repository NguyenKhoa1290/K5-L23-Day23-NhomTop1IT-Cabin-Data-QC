<!-- HƯỚNG DẪN: Điền đầy đủ thông tin, sau đó đổi tên file này thành <MSSV>_<HoTen>.md (ví dụ: 23001235_TranVanB.md) trước khi nộp. Xóa dòng chú thích này khi xong. -->
# Báo cáo cá nhân · Day 23

- **MSSV:** `<MSSV_B>`
- **Họ và tên:** `<Họ tên B>`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên B — DMS Sự kiện & EAR

## Phần việc và bằng chứng

1. **Quy tắc DMS đã cài đặt (`src/kiem_cabin.py`):**
   - `todo3_dms_su_kien_vs_frame`: đối chiếu hai chiều `events.csv` ↔ `frames.csv`, kiểm nhãn ngoài `GIA_TRI` và sự kiện trùng/chồng lấn (`su_kien_vs_frame`, `frame_thieu_su_kien`, `gia_tri_khong_hop_le`, `chong_lan`).
   - `todo4_dms_ear`: tính EAR theo ngưỡng riêng từng clip (`ear_vs_nhan`).
   - *(Nếu làm điểm cộng)* `tuychon_dms_mar_kich_ban` (`mar_vs_nhan`, `lech_kich_ban`).
   - Kết quả trên `luyen/CAB-L01`: `<ghi số lỗi tìm đúng / báo nhầm của nhóm quy tắc DMS>`.
2. **Xác nhận bằng mắt & kiểm mẫu ngoài cờ trên `lo/CAB-B01`:**
   - Các cờ DMS đã mở bằng `xem.py ear` và `xem.py dms` đưa vào `ket-qua/issue_list.csv`: `<liệt kê mã I-xxx và ảnh trong ket-qua/issue/>`.
   - Kiểm mẫu ngoài cờ: `<ghi tên clip/đoạn DMS không bị cờ đã xem và kết quả>`.
3. **Kiểm chéo:**
   - Đã kiểm chéo phần Bài 3 & `ket-qua/prompt_ai.md` của Thành viên C: `<ghi 1 câu bằng chứng kiểm chéo>`.

## Điều rút ra

- **Một ca cần kiểm tay điển hình (ví dụ: cờ EAR đúng nhưng chỗ cần sửa lại khác — lỗi nhãn vs lỗi điểm do kính/góc mặt):** `<Mô tả cụ thể mã issue I-xxx, clip, frame>`
- **Cách xác nhận và xử lý:** `<Giải thích dựa trên đồ thị EAR và frame đã mở bằng xem.py>`
- **Một lỗi DMS có thể bị bỏ lọt:** `<Ví dụ: đoạn nhắm mắt ngắn dưới ngưỡng hoặc sai nhãn gaze khác phone>`
