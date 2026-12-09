# Tiến độ phần E — 2026-12-09

## Đã hoàn tất trên nhánh feat/e-qa-report

- Tích hợp code A/B/C và bản sửa D `7ff2b56`; TODO-1–7 có triển khai, D đã sửa cờ belt khi thiếu pose hoặc vẫn còn vai Visible.
- Tiếp nhận nguyên nội dung kiểm ảnh mới của D cho 14 issue. I-039 sửa belt unknown, I-040 sửa seat S3; xóa I-046 khỏi danh sách hiệu lực và lưu lịch sử. Giữ mã B/C và I-047, không đánh lại mã để lấp khoảng trống.
- Report chạy trực tiếp từ checker tích hợp: **71 cờ = 29 hồ sơ + 19 DMS + 23 OMS**, trong đó **14 OMS mức cao**.
- **46/46 issue khớp report, bao phủ 14/14 OMS cao**, 36 ảnh bằng chứng. Nhãn nguồn: 45 lỗi thật, 1 hợp lệ.
- Kiểm chéo hồ sơ A: 13 issue và 10 dòng ngoài cờ; không có mâu thuẫn trong phạm vi CSV đã đối chiếu.
- Bùi Văn Thắng đã kiểm **10/10 ảnh OMS ngoài cờ, không phát hiện lỗi**. Đã điền người xác nhận và đối chiếu lại mẫu sau tích hợp D. Thông báo của D rằng chưa có người xem là thông tin cũ.
- Lô luyện bắt buộc: precision **92,86%**, recall **100%**, grader 40/40 điểm script; 8/8 tests sẵn có PASS trên code tích hợp. Không coi là điểm chấm CAB-B01.
- Ô 4 và báo cáo cá nhân E đã cập nhật theo report thật; bản prompt AI của C có đủ người kiểm chéo.

## Còn lại để bàn giao cuối

| Người | Việc còn lại |
| --- | --- |
| D — Trịnh Xuân Toàn | Kiểm chéo **Ô 4 của E** với report chính thức: từng số 71/29/19/23/14, 46 issue, 10 ảnh đã kiểm; gửi kết quả kiểm chéo. Không yêu cầu người dùng xem lại 10 ảnh đã xác nhận. |
| A — Nguyễn Đăng Khoa | Review/tích hợp PR E (đã bao gồm bản sửa D) vào main; chạy lại report/tests ở commit cuối và xác nhận quyết định lô. |
| E — Bùi Văn Thắng | Nếu code thay đổi khi merge, đối chiếu lại report/issue/mẫu; tự hoàn thành Ô 5 và tự nộp URL fork trên LMS. |

B/C đã cung cấp đầu vào. Mẫu DMS theo báo cáo B được ghi định tính; không dùng 0/720 frame làm tỷ lệ ngoài cờ chung. Phạm vi ứng viên đã loại cờ không bị tính là mẫu người đã xem.

Đề xuất quyết định dữ liệu: **Hold**, chờ nhóm trưởng chốt rõ. Thông báo các thành viên đồng ý đã ghi nhận theo nguồn người dùng, không tự nhận là review chính thức của GitHub.

Các phiên bản 47 issue, 15 OMS cao, 24 OMS, 72 cờ và bản thiếu D 51 cờ là lịch sử, đã được thay bằng số liệu trên.
