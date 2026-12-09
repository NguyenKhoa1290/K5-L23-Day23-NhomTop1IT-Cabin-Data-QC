<!-- HƯỚNG DẪN: Điền đầy đủ thông tin, sau đó đổi tên file này thành <MSSV>_<HoTen>.md (ví dụ: 23001238_HoangThiE.md) trước khi nộp. Xóa dòng chú thích này khi xong. -->
# Báo cáo cá nhân · Day 23

- **MSSV:** `<MSSV_E>`
- **Họ và tên:** `<Họ tên E>`
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên E — QA Tổng hợp · Issue List · Ô 4 & Quyết định lô

## Phần việc và bằng chứng

1. **Tổng hợp & chuẩn hóa `ket-qua/issue_list.csv`:**
   - Phối hợp với Thành viên D mở xác nhận ảnh OMS mức `cao` (các mã `I-xxx` trực tiếp mở: `<liệt kê>`), đảm bảo danh sách đạt ≥ 20 cờ và phủ 100% cờ OMS mức `cao`.
   - Chuẩn hóa đủ 11 cột, kiểm tra tính nhất quán giữa mã `quy_tac_script`, đường dẫn ảnh trong `ket-qua/issue/` và điều khoản guideline.
2. **Kiểm mẫu ngoài cờ & viết Ô 4 (`report/team/group_report.md`):**
   - Kiểm tay mẫu không bị script cờ (`...` ảnh OMS, `...` dòng Hồ sơ, tổng hợp cùng mẫu DMS của B) để ước lượng tỷ lệ lỗi bỏ lọt.
   - Đối chiếu toàn bộ số liệu mục quét / số cờ / cờ mức `cao` khớp 100% với `ket-qua/report_CAB-B01.csv`.
   - Tổng hợp rủi ro, giới hạn script và đề xuất quyết định lô (`Release` / `Hold` / `Rework`) có dẫn chứng mã issue.
3. **Kiểm chéo:**
   - Đã kiểm chéo phần Hồ sơ (TODO-1, TODO-2) và danh sách hồ sơ nộp của Nhóm trưởng (Thành viên A): `<ghi 1 câu bằng chứng kiểm chéo>`.

## Điều rút ra

- **Một phát hiện quan trọng khi kiểm tay / kiểm mẫu ngoài cờ:** `<Mô tả ca hợp lệ bị cờ nhầm hoặc lỗi bỏ lọt tìm thấy khi kiểm tay>`
- **Cách phân tích và tác động tới quyết định lô:** `<Giải thích vì sao nhóm chốt quyết định Release / Hold / Rework và việc cần ưu tiên sửa trước>`
- **Bài học về giới hạn của QC tự động:** `<Tóm tắt ngắn gọn mối quan hệ giữa máy quét và người xác nhận>`
