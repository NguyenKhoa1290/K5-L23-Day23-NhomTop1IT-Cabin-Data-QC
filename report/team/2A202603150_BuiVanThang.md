# Báo cáo cá nhân · Day 23

- MSSV: 2A202603150.
- Họ và tên: Bùi Văn Thắng.
- Nhóm: NhomTop1IT (K5 · L23).
- Vai trò: E — QA tổng hợp, issue list, Ô 4 và kiểm chéo A.
- Ngày cập nhật: 2026-12-09.

## Phần việc và bằng chứng

1. Tổng hợp **46 issue hiệu lực**, **36 ảnh** và ba bảng đối chiếu mã B/C/D. Giữ B I-014–I-025, C I-026–I-032; D I-033–I-045 và I-047. Rút I-046 là cờ nhầm đã hết sau sửa D, lưu lịch sử tại `ket-qua/qa/retired_I-046.json`. Không tái dùng mã hoặc thay đổi mã thành viên đã ghi trong báo cáo.
2. Tiếp nhận CSV C-001–C-007 chính thức, giữ nguyên điều khoản/hướng sửa; cập nhật toàn bộ ghi chú và hành động kiểm ảnh của D từ `7ff2b56`, đặc biệt I-039 sửa belt unknown và I-040 sửa seat S3. Kết luận hình ảnh do B/C/D cung cấp; E chuẩn hóa và đối chiếu đầu ra.
3. Kiểm chéo hồ sơ A bằng bảng nguồn: 13 issue và 10 dòng ngoài cờ. Các kiểm tra gồm phiếu C021 đã rút, C026 thiếu mục rut_lai, C045 tick hộ, rò rỉ P002 và ma trận phủ. Chưa thấy mâu thuẫn trong phạm vi CSV đối chiếu; không nhận là đã xác minh phiếu giấy/nội dung video.
4. Đã kiểm đủ **10 ảnh OMS ngoài cờ**, không phát hiện lỗi: 1, 4, 7, 13, 14, 22, 24, 32, 35, 40. Kết quả do tôi xác nhận trong chat, đã ghi tại `ket-qua/qa/oms_outside_review.csv`; trợ lý không được ghi là người thay tôi kiểm ảnh. Cả 10 ảnh vẫn ngoài cờ sau tích hợp D.
5. Đồng bộ bản tích hợp A–D trên nhánh E và chạy checker thật: **71 cờ, 29 hồ sơ, 19 DMS, 23 OMS, 14 OMS cao**; **46/46 issue khớp**, **14/14 OMS cao có issue**. Bằng chứng trong `ket-qua/report_CAB-B01.csv`, `ket-qua/qa/current_summary.json`, `current_issue_report_check.csv`.
6. Lô luyện sau tích hợp đạt precision bắt buộc **92,86%**, recall **100%**, grader 40/40 điểm script; 8/8 tests sẵn có PASS. Viết Ô 4 theo số liệu thật; đề xuất Hold theo các issue có bằng chứng. D đã kiểm chéo số liệu Ô 4 và xác nhận hoàn tất theo thông báo của Bùi Văn Thắng; ghi nhận tại `ket-qua/qa/cross_review_D.json`.

## Điều rút ra

- Cùng cờ thieu_mat_na nhưng I-039 cần sửa belt về unknown do ngực bị che, còn I-040 cần sửa seat về S3 vì dây đã tồn tại. Phải dựa kiểm ảnh để chọn đúng chỗ sửa.
- I-046 là bài học phân biệt không có pose với hai vai bị che; thiếu dữ liệu điểm không chứng minh trạng thái dây sai. I-044 thiếu pose vẫn cần bổ sung.
- Mẫu 10 ảnh không phát hiện lỗi và tỷ lệ 45/46 lỗi thật trong danh sách có chủ đích không chứng minh chất lượng toàn lô hoặc recall CAB-B01.

## Bàn giao cuối

Phần việc E và báo cáo đã hoàn thành, D đã xác nhận kiểm chéo xong. Bàn giao nhóm trưởng tích hợp nhánh E vào main và nộp bài. Nếu checker thay đổi khi tích hợp phải chạy lại số liệu. Ô 5 là phần tôi tự đánh giá và nộp riêng trên LMS; không công khai hoặc tự điền điểm thay người học.
