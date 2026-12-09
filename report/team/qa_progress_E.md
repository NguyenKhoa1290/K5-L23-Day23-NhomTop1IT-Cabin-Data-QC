# Tiến độ QA của E — cập nhật 2026-12-09

**Cập nhật mới nhất:** đã kiểm 10/10 ảnh OMS ngoài cờ, không phát hiện lỗi theo xác nhận của Bùi Văn Thắng. A/B/C/D đồng ý theo thông báo người dùng. B/C đã merge; bản tích hợp hiện vẫn thiếu code D (TODO-6/7 = pass). Chạy thật có 51 cờ, P=100%, R=84,6%; còn chờ A/D tích hợp để chốt số liệu. Xem `ket-qua/qa/finalization_status.md`. Các mục chờ kiểm ảnh và PR B/C bên dưới là lịch sử trước cập nhật này.

## Đã cập nhật sau lần nhận CSV C

- Tiếp nhận `issue_rows_C_gui_E.csv` chính thức gồm C-001–C-007; thay diễn giải E tự tổng hợp bằng điều khoản, hướng sửa và kết luận C gửi. Giữ mã chung I-026–I-032; danh sách vẫn 47 dòng, 36 ảnh. Mã B I-014–I-025 và D I-033–I-047 không đổi.
- Lưu nguyên bản nguồn C trong `local/issue_rows_C_gui_E.csv` (bị Git bỏ qua); ghi hash nguồn trong `ket-qua/qa/sources.json`, cập nhật bảng C mapping.
- B đã có MSSV **2A202603161**, báo cáo cá nhân và kết quả mẫu DMS tại commit `db74159`. Đã đồng bộ dòng thông tin B mới trên main vào TEAM của E, giữ đầy đủ thông tin năm thành viên.
- B đã approve PR C #2 sau khi C sửa tên người kiểm chéo. Đã tiếp nhận bản `prompt_ai.md` mới của C tại commit `f77bbf2`.
- C đã hoàn tất kiểm chéo D và báo lỗi logic/hướng sửa OMS. E tái hiện hai trường hợp liên quan `belt_khong_can_cu`; log tại `ket-qua/qa/feedback_D.md`. D vẫn chưa push bản sửa sau `545a8ed`.

## Phần đã làm trước đó và còn hiệu lực

- Đối chiếu 13 issue hồ sơ A và 10 dòng hồ sơ ngoài cờ; chưa thấy mâu thuẫn trong phạm vi CSV đã kiểm.
- 47/47 issue khớp snapshot, 15/15 cờ OMS cao có dòng tương ứng. Đây là kiểm độ phủ/kết nối, không chứng nhận mọi kết luận kiểm ảnh còn đúng sau feedback C.
- Code checker B/C/D không đổi so với snapshot; CAB-L01 bắt buộc P=92,86%, R=100%; CAB-B01 tạm 72 cờ. Các con số phải chạy lại sau D sửa và A tích hợp.
- Đã có báo cáo cá nhân E, nháp Ô 4, 10 ảnh OMS ngoài cờ và bảng ghi kết quả.

## Tiến độ team và đầu vào còn cần

| Người | Đã có | Còn cần để E chốt |
| --- | --- | --- |
| A — Khoa | TODO-1/2 và danh tính nâng cao trên main; 13 issue hồ sơ | Review/tích hợp B/C/D/E, gửi commit cuối và report tái tạo; duyệt quyết định lô |
| B — Hùng | TODO-3/4 và MAR/kịch bản, 12 issue, 16 ảnh, MSSV/báo cáo cá nhân; mẫu DMS đã báo; PR #1 đang mở | Chốt khoảng frame thực sự ngoài cờ chung A–D và bằng chứng tương ứng; không cần gửi lại 12 issue, ảnh cũ hoặc MSSV |
| C — Lượng | TODO-5 và nâng cao, prompt 5 sai/5 đúng, 7 issue chính thức/7 ảnh; kiểm chéo D đã có feedback; PR #2 được B approve | Không thiếu CSV hay bước kiểm chéo nữa; phối hợp đối chiếu phản hồi của D khi D sửa |
| D — Toàn | TODO-6/7 và OMS nâng cao, 15 dòng/13 ảnh đã xác nhận trước đây, báo cáo cá nhân | Xử lý feedback C ở ảnh 31/33/38 và lỗi logic belt; push bản sửa, mở PR; kiểm chéo phần E. Không yêu cầu xác nhận lại toàn bộ các dòng không liên quan |
| E — Thắng | Tổng hợp/đối chiếu, kiểm hồ sơ, báo cáo nháp; Draft PR #4 đang mở | Kiểm 10 ảnh OMS ngoài cờ, chốt phạm vi DMS với B; chạy lại mọi số liệu và coverage sau merge; nhận D review/A duyệt; hoàn thành Ô 5 riêng |

## Mẫu DMS B đã báo: cần chốt phạm vi

B ghi đã xem `cab_1006` và phần ngoài sự kiện của `cab_1002`, không thấy lỗi lọt. Sau khi gộp quy tắc C, hai clip đều có cờ ở một số khoảng; không dùng 0/720 frame để tính tỷ lệ ngoài cờ chung.

E đã loại tất cả cờ DMS của snapshot và lập `ket-qua/qa/dms_outside_scope_check.csv`:

- `cab_1006`: 0–19, 81–121, 189–219, 231–359 — 221 frame ứng viên.
- `cab_1002`: 0–29, 61–119, 270–359 — 179 frame ứng viên.

400 frame này là kết quả lọc phạm vi, chưa phải xác nhận B đã xem toàn bộ. Nhờ B chỉ rõ đã xem khoảng nào/ảnh nào trong các khoảng phù hợp. Sau khi sửa checker, xác định lại phạm vi một lần nữa.

## Phần người kiểm ảnh cần làm

Mở 10 ảnh OMS ngoài cờ: **1, 4, 7, 13, 14, 22, 24, 32, 35, 40** tại `ket-qua/qa/ngoai_co/`, điền `status`, `loi_phat_hien`, `nguoi_xac_nhan`, `ghi_chu` trong `ket-qua/qa/oms_outside_review.csv`.

Kiểm thiếu người/vật thể, box lỏng/lệch, sai ghế/tuổi/dây, mặt nạ và pose. Sau D sửa và A tích hợp, đối chiếu lại mẫu có còn ngoài cờ không. Chưa có dòng nào trong bảng này được ghi là đã kiểm ảnh.

Hướng dẫn nhóm yêu cầu: “Tuyệt đối không dán ảnh mặt / video / thông tin cá nhân thật vào trợ lý AI.” Ảnh được dựng cục bộ cho người kiểm; không tự điền đã xem hoặc không có lỗi.

## Trạng thái nộp

- PR B #1 mở; PR C #2 mở và được B approve; PR E #4 Draft mở. Chưa thấy PR D và chưa có nhánh B/C/D/E nào merge vào main.
- Chưa có report CAB-B01 chính thức từ checker tích hợp; Ô 4 vẫn là bản nháp, đề xuất Hold chờ nhóm duyệt.
- Nhãn nguồn còn 46 lỗi thật/1 hợp lệ; feedback mới khiến các dòng OMS liên quan chưa được chốt. Không dùng tỷ lệ 46/47 như kết quả cuối.
- Chưa có review chính thức của D cho phần E trên PR #4 tại lần kiểm tra này.
- Ô 5 `local/tu_cham_2A202603150.csv` vẫn để trống, chờ người dùng tự chấm và nộp riêng; mỗi người tự nộp URL fork qua LMS.
- Nhánh bàn giao: `feat/e-qa-report`.
