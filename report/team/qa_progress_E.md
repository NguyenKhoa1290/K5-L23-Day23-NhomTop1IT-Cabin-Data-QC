# Tiến độ QA của E — 2026-12-09

## Đã làm

- Cập nhật TEAM: thông tin A/C/D/E và tên B; MSSV B còn chờ.
- Tổng hợp 47 issue, 36 ảnh; cấp mã B I-014–I-025, C I-026–I-032, D I-033–I-047; giữ mã A I-001–I-013.
- Ghi nhận D đã xác nhận; 15/15 OMS cao trong snapshot có issue, 47/47 dòng khớp đầu ra.
- Đối chiếu 13 issue hồ sơ A và 10 dòng hồ sơ ngoài cờ; không có mâu thuẫn trong các trường đã kiểm. Đã lưu bảng bằng chứng.
- Nhận prompt AI nguyên bản từ C. Báo cáo kết quả 5 sai/5 đúng thuộc C, E chưa chạy lại bộ thử riêng đó.
- Chạy thử phần A–D: CAB-L01 bắt buộc P=92,86%, R=100%; CAB-B01 tạm 72 cờ.
- Tạo nháp Ô 4, báo cáo cá nhân E và bộ 10 ảnh OMS ngoài cờ.

## Yêu cầu còn lại theo người

| Người | Yêu cầu tiếp theo | Điều đã có, không cần gửi lại |
| --- | --- | --- |
| A — Khoa | Tích hợp B/C/D, báo commit cuối, chạy tests/report chính thức; duyệt đề xuất Hold sau khi đủ bằng chứng | 13 issue hồ sơ đã được E đối chiếu |
| B — Hùng | Gửi 1–2 mẫu DMS ngoài cờ: clip, khoảng frame, ảnh, kết luận, phiên bản checker; bổ sung MSSV và báo cáo cá nhân | 12 issue và 16 ảnh đã nhận; dùng I-014–I-025 |
| C — Lượng | Kiểm lại câu hành động E đã chuẩn hóa cho I-026–I-032 khi bàn giao; hoàn tất kiểm chéo D | Đã lấy 7 kết luận và 7 ảnh từ báo cáo/nhánh; không cần gửi lại CSV chỉ để đổi định dạng |
| D — Toàn | Kiểm chéo issue list và Ô 4 của E; phối hợp xem mẫu OMS ngoài cờ nếu cần | 15 dòng đã xác nhận được tiếp nhận, không yêu cầu xác nhận lại; mã mới I-033–I-047 |
| E — Thắng | Ghi kết quả 10 ảnh OMS ngoài cờ; cập nhật số liệu cuối sau merge; tự điền Ô 5 | 10 dòng hồ sơ ngoài cờ đã kiểm; ảnh OMS đã chuẩn bị |

## Mẫu OMS cần người kiểm ảnh

Ảnh: **1, 4, 7, 13, 14, 22, 24, 32, 35, 40**.

- Mở `ket-qua/qa/ngoai_co/xem_oms_<image_id>.png`.
- Ghi `status`, `loi_phat_hien`, `nguoi_xac_nhan`, `ghi_chu` trong `ket-qua/qa/oms_outside_review.csv`.
- Kiểm có thiếu người/vật thể, box lỏng/lệch, sai ghế/tuổi/dây, mặt nạ hoặc pose; ghi annotation/toạ độ nếu có lỗi. Không mặc định đúng vì script không cờ.
- Mẫu dựa trên snapshot; xác nhận lại ngoài cờ sau merge.

Hướng dẫn dự án `HUONG_DAN_THANH_VIEN.md` yêu cầu: “Tuyệt đối không dán ảnh mặt / video / thông tin cá nhân thật vào trợ lý AI.” Do đó các ảnh đã được dựng cục bộ để người kiểm xem; không ghi trợ lý AI đã xác nhận hình ảnh hoặc tính các mẫu chờ này là đã kiểm.

## Trạng thái bàn giao

- Code checker của A–D chưa merge trên main; `ket-qua/qa/` chỉ chứa số liệu tạm có nguồn commit.
- Chưa chốt số liệu nộp, chưa chốt quyết định lô thay nhóm, chưa nộp LMS.
- Bàn giao phần E qua nhánh `codex/e-qa-report`; nhóm trưởng review và tích hợp vào main khi phù hợp.
