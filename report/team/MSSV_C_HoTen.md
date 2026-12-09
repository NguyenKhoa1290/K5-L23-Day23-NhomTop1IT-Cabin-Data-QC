<!-- HƯỚNG DẪN: Điền đầy đủ thông tin, sau đó đổi tên file này thành <MSSV>_<HoTen>.md (ví dụ: 23001236_LeThiC.md) trước khi nộp. Xóa dòng chú thích này khi xong. -->
# Báo cáo cá nhân · Day 23

- **MSSV:** `<MSSV_C>`
- **Họ và tên:** `<Họ tên C>`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên C — DMS Bài 3 (Facial Landmark 50) & Quy tắc nhờ AI

## Phần việc và bằng chứng

1. **Quy tắc Bài 3 đã cài đặt (`src/kiem_cabin.py`):**
   - `todo5_bai3_cau_truc`: kiểm trùng `point_id`, thiếu skeleton, `occ_va_out`, đảo trái/phải theo ảnh (`trung_point_id`, `thieu_skeleton`, `occ_va_out`, `dao_trai_phai`), gộp frame bằng `gop_frame()`.
   - *(Nếu làm điểm cộng)* `tuychon_bai3_vi_tri` (`diem_ngoai_hop`, `nhay_diem`, `thu_tu_doc`).
   - Kết quả trên `luyen/CAB-L01`: `<ghi số lỗi tìm đúng / báo nhầm của nhóm Bài 3>`.
2. **Quy tắc nhờ AI viết (`ket-qua/prompt_ai.md`):**
   - Hoàn thiện prompt 4 phần bám guideline (chỉ dùng schema và tọa độ giả danh hóa).
   - Thiết kế và chạy thử bộ test: 5 ca SAI cố ý (`.../5` cờ) và 5 ca ĐÚNG (`.../5` cờ), ghi lại các chỗ đã phải chỉnh sửa từ code AI.
3. **Xác nhận bằng mắt & kiểm chéo:**
   - Các cờ Bài 3 đã mở bằng `xem.py dms` và đưa vào `ket-qua/issue_list.csv`: `<liệt kê mã I-xxx và ảnh trong ket-qua/issue/>`.
   - Đã kiểm chéo phần OMS của Thành viên D: `<ghi 1 câu bằng chứng kiểm chéo>`.

## Điều rút ra

- **Một cờ Bài 3 cần kiểm tay hoặc điểm sai của code AI sinh ra:** `<Mô tả cụ thể ca Bài 3 hoặc sai sót AI khi xử lý trái/phải theo ảnh / gộp đoạn>`
- **Cách xác nhận và xử lý:** `<Giải thích cách kiểm tra bằng xem.py dms hoặc bộ test 5 sai / 5 đúng>`
- **Một lỗi Bài 3 có thể bị bỏ lọt:** `<Ví dụ: điểm lệch nhẹ trong hộp mặt nhưng chưa nhảy quá ngưỡng hoặc không đảo trái/phải>`
