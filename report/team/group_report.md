# Hồ sơ gói dữ liệu cabin — Ô 4: QC CAB-B01

- Nhóm: NhomTop1IT (K5 · L23).
- Người tổng hợp: Bùi Văn Thắng — 2A202603150 (E).
- Người duyệt: Nguyễn Đăng Khoa — 2A202603168 (A), chờ duyệt.
- Ngày cập nhật: 2026-12-09.
- Trạng thái: **BẢN NHÁP QA — chưa chốt nộp**. Các quy tắc A–D còn ở các nhánh riêng.
- Guideline: Day21-DMS, Day22-OMS, Day23-Hồ sơ; mã quy tắc theo `docs/ma-quy-tac.md`.
- Nguồn tạm: `ket-qua/qa/report_CAB-B01_preview.csv`, chạy từng phần được giao từ các commit ghi trong `ket-qua/qa/sources.json`. Đây là tổng đầu ra các nhánh, chưa kiểm chứng tích hợp trong một checker chung.
- Nguồn cuối cần thay thế: `ket-qua/report_CAB-B01.csv`, sinh lại từ commit đã tích hợp và kiểm thử của nhóm trưởng. Chưa có tệp cuối này trên nhánh E.

> **Cập nhật sau xác nhận kiểm ảnh:** Người dùng Bùi Văn Thắng đã kiểm đủ 10 ảnh OMS ngoài cờ và báo không có lỗi (0/10); đã ghi tên người xác nhận trong bảng. Người dùng thông báo A/B/C/D đã đồng ý. Tuy nhiên bản tích hợp kiểm chứng tại `2c9bc66` còn TODO-6/7 = pass, nên hồ sơ chưa thể chốt nộp. Report thực tế `ket-qua/report_CAB-B01.csv` có 51 cờ (29 hồ sơ, 19 DMS, 3 OMS); lô luyện P=100%, R=84,6%, 35/47 issue khớp. Các số liệu 72 cờ và P=92,86% bên dưới là **lịch sử snapshot**, không phải số liệu checker tích hợp cuối. Xem `ket-qua/qa/finalization_status.md`.

## 1. Lịch sử snapshot trước tích hợp (chưa dùng để nộp)

| Phần | Số mục đầu vào | Tổng cờ tạm | Cao | Trung bình | Thấp |
| --- | --- | ---: | ---: | ---: | ---: |
| Hồ sơ | 354 dòng manifest; 110 người; 56 phiếu; 354 dòng chia tập; 15 ô ma trận | 29 | 26 | 3 | 0 |
| DMS | 8 clip; 2.880 frame; 11 sự kiện; 143.695 dòng landmark | 19 | 13 | 5 | 1 |
| OMS | 40 ảnh; 264 annotation COCO; 96 skeleton pose, 1.632 dòng điểm | 24 | 15 | 3 | 6 |
| **Tổng** | Các số mục khác đơn vị nên không cộng | **72** | **54** | **11** | **7** |

Các phần được gọi: hồ sơ cơ bản đã chỉnh + TODO-1/2 + danh tính nâng cao (A); sự kiện cơ bản + TODO-3/4 + MAR/kịch bản (B); TODO-5 + vị trí Bài 3 (C); OMS cơ bản + TODO-6/7 + OMS nâng cao (D). Không gọi checker thiếu phiếu cơ bản cũ.

### Kết quả lô luyện CAB-L01

- 46 cờ: 31 lỗi khớp riêng biệt, 10 cờ trùng theo grader, 5 cờ nhầm theo đáp án lô luyện.
- Bắt buộc: precision **26/28 = 92,86%**, recall **26/26 = 100%**; grader lô luyện cho **40/40 điểm script**. Đây không phải điểm chấm CAB-B01.
- Điểm cộng: precision **5/8 = 62,5%**, recall **5/5 = 100%**.
- Riêng hồ sơ A: 19 cờ, 11 lỗi khớp riêng biệt, 8 trùng, 0 cờ nhầm; precision/recall bắt buộc đều 100%.
- Log: `ket-qua/qa/grade_CAB-L01.txt`, `ket-qua/qa/grade_A_hoso.txt`.
- 8/8 tests sẵn có chạy đạt trên code local nền `16ccbcb`; chưa coi đây là tests của code đã merge A–D.

### Thống kê mã quy tắc trên CAB-B01, bản tạm

| Phần | Mã quy tắc | Mức | Số cờ |
| --- | --- | --- | ---: |
| dms | `chong_lan` | cao | 1 |
| dms | `dao_trai_phai` | cao | 1 |
| dms | `diem_ngoai_hop` | tb | 1 |
| dms | `ear_vs_nhan` | tb | 2 |
| dms | `end_nho_hon_start` | cao | 1 |
| dms | `frame_thieu_su_kien` | cao | 2 |
| dms | `gia_tri_khong_hop_le` | cao | 1 |
| dms | `mar_vs_nhan` | tb | 1 |
| dms | `nhay_diem` | tb | 1 |
| dms | `occ_va_out` | cao | 1 |
| dms | `su_kien_qua_ngan` | cao | 1 |
| dms | `su_kien_vs_frame` | cao | 3 |
| dms | `thieu_skeleton` | cao | 1 |
| dms | `thu_tu_doc` | thap | 1 |
| dms | `trung_point_id` | cao | 1 |
| hoso | `danh_tinh_bien_so` | cao | 1 |
| hoso | `danh_tinh_gps` | cao | 1 |
| hoso | `danh_tinh_gps_nang_cao` | cao | 1 |
| hoso | `danh_tinh_ten` | cao | 1 |
| hoso | `danh_tinh_ten_nang_cao` | cao | 1 |
| hoso | `o_thieu` | tb | 3 |
| hoso | `phieu_khong_hop_le` | cao | 14 |
| hoso | `phieu_sai_nguoi` | cao | 1 |
| hoso | `ro_ri_nguoi` | cao | 1 |
| hoso | `synth_trong_test` | cao | 3 |
| hoso | `thieu_phieu` | cao | 2 |
| oms | `belt_khong_can_cu` | cao | 2 |
| oms | `ghe_tre_khong_tre` | thap | 6 |
| oms | `ghe_tre_lech` | cao | 1 |
| oms | `mat_na_phu_tay` | cao | 1 |
| oms | `mat_na_trung` | cao | 1 |
| oms | `pose_dao_lr` | cao | 1 |
| oms | `pose_occ_out` | cao | 1 |
| oms | `pose_thieu_scope` | cao | 1 |
| oms | `seat_theo_hong` | tb | 3 |
| oms | `thieu_mat_na` | cao | 3 |
| oms | `thieu_pose` | cao | 1 |
| oms | `thieu_thuoc_tinh` | cao | 1 |
| oms | `tre_ghe_lai` | cao | 1 |
| oms | `trung_ghe` | cao | 1 |

## 2. Người xem gì và nguồn xác nhận

### 2.1. Danh sách issue

`ket-qua/issue_list.csv` có **47 dòng**: 46 dòng kết luận `loi_that`, 1 dòng `hop_le`, từ các nguồn sau:

| Người cung cấp | Mã chung | Số dòng | Căn cứ |
| --- | --- | ---: | --- |
| A | I-001–I-013 | 13 | Hồ sơ A; E đã đối chiếu CSV nguồn, lưu `ket-qua/qa/hoso_crosscheck.csv` |
| B | I-014–I-025 | 12 | File B gửi; đủ 16 ảnh bằng chứng; mã đã cấp giữ nguyên |
| C | I-026–I-032 | 7 | CSV chính thức `issue_rows_C_gui_E.csv`, C-001–C-007: 6 lỗi thật, 1 hợp lệ; đủ 7 ảnh. Giữ nguyên điều khoản, hướng sửa và kết luận C gửi |
| D | I-033–I-047 | 15 | 15 dòng D, 13 ảnh; Bùi Văn Thắng xác nhận ngày 2026-12-09 rằng D đã hoàn tất xác nhận |

- E đã kiểm cấu trúc 11 cột, mã liên tục/không trùng, liên kết ảnh và khớp report; không nhận là đã trực tiếp kiểm ảnh thay B/C/D.
- 47/47 dòng khớp phần, đối tượng, vị trí và mã quy tắc trong report tạm; **15/15 cờ OMS mức cao** có issue. Bằng chứng máy kiểm: `ket-qua/qa/issue_report_check.csv`.
- 36 ảnh bằng chứng tại `ket-qua/issue/` có nội dung đúng blob Git của người cung cấp.
- Nhãn hiện lưu theo nguồn là **46 `loi_that`, 1 `hop_le`**. Chưa chốt precision kiểm tay: kiểm chéo mới của C phát hiện các kết luận/hướng sửa OMS tại ảnh 31/33/38 cần D đối chiếu lại, trong đó I-046 phát sinh do thiếu pose. Không dùng 46/47 như tỷ lệ xác nhận cuối. Mẫu có chủ đích, nhiều cờ cùng nguyên nhân và không đo recall CAB-B01.
- Cặp cùng nguyên nhân B: I-014/I-015, I-018/I-019, I-021/I-022. Các dòng hồ sơ đại diện còn nhóm nhiều file; không dùng 47 làm số lỗi gốc độc lập.
- I-032 là ca hợp lệ: camera táp-lô, đầu ngửa làm thứ tự dọc mắt/mũi khác thông thường. Giữ nguyên nhãn theo xác nhận C.

### 2.2. Mẫu ngoài cờ

- **Đã đối chiếu bảng:** 10 dòng hồ sơ (8 `real`, 2 `synth`), loại các đối tượng/person/phiếu và ô ma trận bị cờ trong snapshot. Chọn seed 23 và bổ sung đối chứng `cab_2019.mp4` có ghi chú GPS tắt. Kết quả: 0/10 dòng có mâu thuẫn trong các trường phiếu/chia tập đã đối chiếu. Danh sách, khóa và giá trị nguồn: `ket-qua/qa/hoso_outside_sample.csv`.
- **OMS đã kiểm tay theo xác nhận của Bùi Văn Thắng:** 10 ảnh không có bất kỳ cờ OMS trong snapshot, seed 23: **1, 4, 7, 13, 14, 22, 24, 32, 35, 40**. Ảnh có nhãn tại `ket-qua/qa/ngoai_co/`; bảng đã điền kết quả không phát hiện lỗi: `ket-qua/qa/oms_outside_review.csv`.
- **DMS ngoài cờ:** B đã báo kết quả trong `report/team/2A202603161_PhamVanHung.md` tại commit `db74159`: đã xem `cab_1006` và phần ngoài sự kiện của `cab_1002`, không thấy lỗi lọt. Đây là phạm vi ngoài cờ của phần B; sau khi thêm C, `cab_1006` có cờ Bài 3 và `cab_1002` có thêm cờ 30–60. Chưa dùng tỷ lệ 0/720 frame B ghi như tỷ lệ ngoài cờ toàn nhóm. E đã lập `ket-qua/qa/dms_outside_scope_check.csv`: các khoảng không có cờ DMS nào trong snapshot là `cab_1006`: 0–19, 81–121, 189–219, 231–359; `cab_1002`: 0–29, 61–119, 270–359. Tổng 400 frame chỉ là phạm vi ứng viên sau loại cờ, chưa coi B đã xác nhận toàn bộ. Cần B chốt khoảng thực sự đã xem và bằng chứng phù hợp.
- Chưa tính tỷ lệ lỗi lọt chung. 0/10 hồ sơ chỉ mô tả phần nhất quán CSV đã kiểm; không chứng minh nội dung ảnh/video/phiếu giấy đúng.
- Sau merge phải kiểm lại mọi mẫu có còn ngoài cờ hay không, rồi bổ sung số mục thực sự đã xem và kết quả vào đây.

## 3. Rủi ro và giới hạn

- Hồ sơ: đã xác nhận 13 issue đại diện bằng bảng nguồn; CSV không xác thực được bản phiếu giấy hoặc metadata ánh sáng/kịch bản có đúng nội dung video hay không.
- DMS: nhãn EAR bất thường có thể do điểm mắt sai, không phải nhãn eye sai. I-017 yêu cầu chỉnh landmark do lóa theo B; I-018/I-019 yêu cầu chỉnh nhãn eye. Không sửa đồng loạt theo cùng mã cờ.
- OMS: kiểm số liệu 264 bbox COCO XYWH, đổi sang XYXY bằng `(x, y, x+w, y+h)`. Cả 40 ảnh đúng kích thước 1280×800; chưa thấy bbox không hợp lệ/vượt biên. Kiểm hình học này không đánh giá box ôm sát hay bỏ sót đối tượng và không thay thế kiểm ảnh.
- Theo grader lô luyện còn 5 cờ bị tính nhầm, tất cả thuộc OMS: `thieu_mat_na` ảnh 3/ann=19 và 13/ann=73; `ghe_tre_khong_tre` ảnh 1/ann=4 và 16/ann=88; `seat_theo_hong` ảnh 2/ann=13. Đây là các ca cần D xem khi tinh chỉnh, không tự sửa kết luận CAB-B01 dựa trên đáp án CAB-L01.
- **Feedback kiểm chéo C → D tại commit `f77bbf2`:** D chưa có commit sửa sau `545a8ed`. E đã tái hiện lỗi `belt_khong_can_cu`: `not all(...)` cờ cả trường hợp một vai Visible, và không có pose cũng bị xem là vai không Visible. I-046 (ảnh 31/ann=206) cần phân biệt thiếu pose với thiếu căn cứ dây; không đổi belt chỉ vì chưa có dữ liệu điểm. C còn yêu cầu xem lại hướng sửa ở ảnh 33 và 38 (I-039/I-040; đối chiếu thêm I-047 cùng ảnh 33). D cần sửa checker, chốt lại từng kết luận liên quan rồi chạy lại report. Hồ sơ D xác nhận trước đó được giữ dấu nguồn, không thay thế giải quyết feedback mới. Chi tiết: `ket-qua/qa/feedback_D.md`.
- Danh sách issue hiện phản ánh snapshot; nếu A/D đổi checker phải chạy lại kiểm độ phủ 100% OMS cao. Có đủ 47 dòng chưa đồng nghĩa hồ sơ nộp đã hoàn tất.

## 4. Quyết định lô

**Đề xuất của E: Hold. Chờ A và nhóm duyệt quyết định cuối.**

Căn cứ:

1. I-001–I-005: dữ liệu mô phỏng có dấu hiệu định danh theo bài; I-006–I-010: thiếu/sai/không hợp lệ phiếu, gồm 5 clip thuộc phiếu C021 đã rút; I-011/I-012: synthetic ở test và rò rỉ P002 giữa train/test.
2. I-014–I-031: lỗi sự kiện, nhãn và landmark cần xử lý; I-032 là ngoại lệ hợp lệ, giữ nguyên.
3. I-033–I-047: các dòng OMS đã nhận xác nhận của D; feedback mới từ C về ảnh 31/33/38 đang chờ giải quyết. Chỉ chốt lỗi thật/hợp lệ và hướng sửa cuối sau khi D đối chiếu lại các dòng liên quan.

Việc cần hoàn tất trước khi cân nhắc Release:

- A phối hợp bên thu thập xử lý phiếu, định danh, chia tập và kế hoạch bổ sung độ phủ I-013; B/C/D xử lý nhãn theo issue. Trong bài nộp giữ nguyên dữ liệu lab, ghi hành động khắc phục thay vì sửa dữ liệu gốc.
- A tích hợp code, chạy tests và report chính thức; E đối chiếu lại mọi số liệu và coverage.
- Đã hoàn tất 10 ảnh OMS ngoài cờ, không phát hiện lỗi; B chốt lại phạm vi mẫu DMS đã báo theo cờ chung A–D; D xử lý feedback kiểm chéo. Ghi rủi ro còn lại và tiêu chí chấp nhận.
- Nhóm trưởng duyệt Ô 4, D kiểm chéo phần E; không ghi đã duyệt trước khi có xác nhận.
