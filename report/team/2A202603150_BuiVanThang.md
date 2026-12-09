# Báo cáo cá nhân · Day 23

- MSSV: 2A202603150.
- Họ và tên: Bùi Văn Thắng.
- Nhóm: NhomTop1IT (K5 · L23).
- Vai trò: E — QA tổng hợp, issue list, Ô 4 và kiểm chéo A.
- Ngày cập nhật: 2026-12-09.
- Trạng thái: bản tiến độ; chờ kết quả kiểm ảnh ngoài cờ, tích hợp cuối và kiểm chéo của D.

## Phần việc và bằng chứng đã hoàn thành

1. Tổng hợp **47 dòng issue** trong `ket-qua/issue_list.csv` và **36 ảnh** bằng chứng từ các thành viên. Giữ I-001–I-013 của A, cấp B I-014–I-025, C I-026–I-032 và D I-033–I-047. Tiếp nhận CSV chính thức C-001–C-007 do C gửi, thay toàn bộ phần diễn giải C trước đó bằng nội dung nguồn và giữ nguyên mã chung. Lưu bảng đối chiếu `ket-qua/issue_B_mapping.csv`, `issue_C_mapping.csv`, `issue_D_mapping.csv`; giữ rõ nguồn xác nhận và các cặp cùng nguyên nhân.
2. Kiểm 11 cột CSV, mã liên tục, đường dẫn, commit nguồn và khớp cờ: **47/47 dòng khớp**, **15/15 cờ OMS cao được bao phủ** trên snapshot A–D. D đã xác nhận các dòng OMS, theo thông tin tôi cung cấp trong phiên làm việc ngày 2026-12-09; phần của E là chuẩn hóa và đối chiếu đầu ra. Tôi không ghi nhận việc tổng hợp ảnh là đã trực tiếp mở xem thay các thành viên.
3. Kiểm chéo A: đối chiếu **13 issue hồ sơ** với manifest/phiếu/chia tập/ma trận; kết quả nằm trong `ket-qua/qa/hoso_crosscheck.csv`. Kiểm lại C021 rút đồng ý (5 clip), C026 thiếu rut_lai (5 clip), C045 nhân viên tick (4 clip), P002 train/test và 3 ô thiếu khau_trang (0/10, 7/10, 8/10). Chấm riêng A trên lô luyện: 11/11 lỗi, 0 cờ nhầm, 8 cờ trùng không cộng thêm điểm.
4. Chạy `src/qa_snapshot.py` để ghép đầu ra các hàm được giao từ commit cố định. Lô luyện đạt **precision bắt buộc 92,86%, recall 100%**; lô chấm có **72 cờ tạm (29 hồ sơ, 19 DMS, 24 OMS)**. Đây là đối chiếu trước merge, chưa phải chứng nhận checker tích hợp cuối.
5. Đối chiếu **10 dòng hồ sơ ngoài cờ** (8 real, 2 synth), chưa thấy mâu thuẫn trong phạm vi CSV; lưu tại `ket-qua/qa/hoso_outside_sample.csv`. Chuẩn bị 10 ảnh OMS ngoài cờ và bảng ghi kết quả, chưa tính các ảnh đó là đã kiểm tay.
6. Viết bản nháp Ô 4 tại `report/team/group_report.md`, gồm nguồn số liệu tạm, kết quả xác nhận của A–D, cách chọn mẫu, rủi ro và **đề xuất Hold chờ nhóm duyệt**. Tiếp nhận nguyên bản `ket-qua/prompt_ai.md` từ nhánh C; phần thử 5 sai/5 đúng được C báo cáo, không ghi là E đã chạy lại bộ thử đó.
7. Cập nhật tiến độ mới: B đã có MSSV 2A202603161, báo cáo cá nhân và kiểm chéo C; PR C đã được B approve sau khi sửa tên người kiểm chéo. Tiếp nhận kết quả mẫu DMS B ghi, nhưng lập bảng loại cờ chung trước khi tính phạm vi ngoài cờ. Đọc feedback C → D và tái hiện được lỗi `belt_khong_can_cu` với pose rỗng và một vai Visible; lưu bằng chứng tại `ket-qua/qa/feedback_D.md`. Chưa đổi kết luận D thay người kiểm ảnh.

## Điều rút ra

- I-017 và I-018/I-019 cùng liên quan EAR nhưng hướng sửa khác nhau: ca lóa kính cần sửa landmark theo B, ca mắt nhắm thật cần sửa nhãn eye. Mã cờ là câu hỏi để kiểm, không đủ để tự quyết chỗ sửa.
- I-032 do C xác nhận hợp lệ cho thấy camera thấp và đầu ngửa có thể làm quy tắc thứ tự dọc báo nhầm. Giữ nguyên ca hợp lệ và mô tả giới hạn có giá trị hơn sửa hàng loạt.
- 47 dòng issue không phải 47 lỗi gốc độc lập. Giữ liên kết cặp cờ cùng nguyên nhân và không dùng tỷ lệ 46/47 của mẫu chọn có chủ đích để suy ra chất lượng toàn bộ lô.

## Phần còn lại trước khi nộp

- Đã kiểm đủ 10 ảnh OMS ngoài cờ, không có lỗi (người dùng xác nhận ngày 2026-12-09); B chốt phạm vi/bằng chứng cho kết quả DMS ngoài cờ đã báo. Sau feedback D được sửa, cập nhật lại kết luận OMS và precision mẫu.
- Sau A merge, chạy report/tests cuối và đối chiếu lại issue, mẫu ngoài cờ, Ô 4.
- Nhận kiểm chéo của D và quyết định lô cuối của A/nhóm.
- Tự điền Ô 5 `local/tu_cham_2A202603150.csv`, nộp riêng LMS và nộp URL fork. Chưa tự chấm điểm hay xác nhận đã nộp.

## Cập nhật hoàn thiện

Đã ghi kết quả 10/10 ảnh OMS ngoài cờ không phát hiện lỗi và thông báo đồng ý của A/B/C/D do người dùng cung cấp. Đã chạy checker thật tại 2c9bc66: 51 cờ, lô luyện P=100%, R=84,6%, 8 tests PASS. Hai hàm TODO-6/7 vẫn pass nên còn chờ đưa code D vào bản tích hợp; xem ket-qua/qa/finalization_status.md. Không coi snapshot cũ là kết quả cuối.
