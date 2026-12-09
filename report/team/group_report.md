# Hồ sơ gói dữ liệu cabin — Ô 4: QC CAB-B01

- Nhóm: NhomTop1IT (K5 · L23).
- Người tổng hợp: Bùi Văn Thắng — 2A202603150 (E); Nhóm trưởng duyệt & tích hợp `main`: Nguyễn Đăng Khoa — 2A202603168 (A).
- Ngày cập nhật: 2026-12-09.
- Trạng thái: **hoàn thành QC, kiểm chéo đầy đủ và đã tích hợp toàn bộ PR (#1, #2, #4, #5) vào `main`; sẵn sàng nộp bài**.
- Guideline: Day21-DMS, Day22-OMS, Day23-Hồ sơ; mã theo `docs/ma-quy-tac.md`.
- Nguồn số liệu: `ket-qua/report_CAB-B01.csv`, sinh trực tiếp bằng `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv`.
- Code D được tích hợp từ `7ff2b56`; dấu kiểm SHA-256 của checker nằm trong `ket-qua/qa/current_summary.json`. Không dùng lại số liệu lịch sử 51/72 cờ hoặc report 84 cờ của riêng nhánh D.

## 1. Máy quét gì

| Phần | Số mục đầu vào | Tổng cờ | Cao | Trung bình | Thấp |
| --- | --- | ---: | ---: | ---: | ---: |
| Hồ sơ | 354 dòng manifest; 110 người; 56 phiếu; 354 dòng chia tập; 15 ô ma trận | 29 | 26 | 3 | 0 |
| DMS | 8 clip; 2.880 frame; 11 sự kiện; 143.695 dòng landmark | 19 | 13 | 5 | 1 |
| OMS | 40 ảnh; 264 nhãn COCO; 96 skeleton pose / 1.632 dòng điểm | 23 | 14 | 3 | 6 |
| **Tổng** | Không cộng số mục khác đơn vị | **71** | **53** | **11** | **7** |

Đã chạy TODO-1–7 và các phần nâng cao A/B/C/D; không gọi checker thiếu phiếu cơ bản cũ.

### Kết quả lô luyện CAB-L01

- 46 cờ; 31 lỗi khớp riêng biệt, 10 cờ trùng và 5 cờ bị grader tính nhầm.
- Bắt buộc: precision **26/28 = 92,86%**, recall **26/26 = 100%**, grader lô luyện **40/40 điểm script**; không suy ra điểm CAB-B01.
- Điểm cộng: precision **5/8 = 62,5%**, recall **5/5 = 100%**.
- 8/8 tests sẵn có PASS trên checker đã tích hợp. Log chấm: `ket-qua/qa/grade_current_CAB-L01.txt`.

### Thống kê theo mã quy tắc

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
| oms | `belt_khong_can_cu` | cao | 1 |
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

## 2. Người xem gì

### 2.1. Xác nhận cờ

| Nguồn | Mã chung | Số dòng |
| --- | --- | ---: |
| A: hồ sơ, E kiểm chéo bảng nguồn | I-001–I-013 | 13 |
| B: DMS, kết luận và ảnh do B cung cấp | I-014–I-025 | 12 |
| C: CSV chính thức C-001–C-007 và ảnh | I-026–I-032 | 7 |
| D: kết luận kiểm ảnh cập nhật tại 7ff2b56 | I-033–I-045 và I-047 | 14 |
| **Tổng** | Giữ mã đã bàn giao, không đánh lại | **46** |

- 46/46 dòng khớp mã quy tắc, đối tượng và vị trí trong report tái tạo; đầy đủ **14/14 cờ OMS mức cao**. Có 36 ảnh bằng chứng. Bảng đối chiếu: `ket-qua/qa/current_issue_report_check.csv`.
- Kết luận nguồn: **45 lỗi thật, 1 hợp lệ**. Tỷ lệ lỗi thật theo dòng đã xác nhận **45/46 ≈ 97,83%**; mẫu có chủ đích, có cờ cùng nguyên nhân, không đại diện ngẫu nhiên toàn lô và không đo recall CAB-B01.
- I-046 đã rút vì cờ nhầm ảnh 31/ann=206 khi thiếu pose; không tái dùng mã đó. I-044 vẫn là lỗi thiếu pose cần bổ sung. Lịch sử: `ket-qua/qa/retired_I-046.json`.
- I-039: ảnh 33/ann=219 sửa belt thành unknown, không bổ sung mặt nạ; cùng gốc I-047.
- I-040: ảnh 38/ann=246 sửa seat từ S4 về S3, giữ mặt nạ dây #247/#248; không vẽ thêm dây.
- I-032 là ca hợp lệ camera táp-lô và đầu ngửa, giữ nguyên nhãn. Các cặp cùng gốc khác: I-014/I-015, I-018/I-019, I-021/I-022. Không coi 46 dòng là 46 lỗi gốc độc lập.
- E chuẩn hóa và đối chiếu dữ liệu; xác nhận hình ảnh thuộc người cung cấp B/C/D. D đã kiểm chéo bảng Ô 4 với report 71 cờ và xác nhận hoàn tất, theo thông báo của Bùi Văn Thắng. Bằng chứng ghi nhận: `ket-qua/qa/cross_review_D.json`.

### 2.2. Kiểm mẫu ngoài cờ

- **OMS:** Bùi Văn Thắng xác nhận đã kiểm đủ 10 ảnh **1, 4, 7, 13, 14, 22, 24, 32, 35, 40**, không phát hiện lỗi. E kiểm lại cả 10 ảnh vẫn không có bất kỳ cờ OMS nào sau tích hợp D. Tỷ lệ ảnh phát hiện lỗi trong mẫu: **0/10**. Danh sách có người xác nhận: `ket-qua/qa/oms_outside_review.csv`; ảnh trong `ket-qua/qa/ngoai_co/`.
- **Hồ sơ:** E đối chiếu 10 dòng ngoài cờ (8 real, 2 synth); không thấy mâu thuẫn trong các trường CSV đã kiểm: **0/10 dòng**. Bằng chứng trong `ket-qua/qa/hoso_outside_sample.csv`. Không xác minh được phiếu giấy hoặc nội dung video bằng phép kiểm này.
- **DMS:** B báo đã xem cab_1006 và phần ngoài sự kiện của cab_1002, không thấy lỗi lọt. Vì có cờ C trong hai clip, chỉ ghi kết quả định tính theo B; không dùng 0/720 frame như tỷ lệ ngoài cờ chung. Bảng khoảng ứng viên đã loại cờ tại `ket-qua/qa/dms_outside_scope_check.csv` không được tính là kiểm tay mới.
- Không gộp các mẫu khác đơn vị thành một tỷ lệ lỗi lọt chung; 0/10 ảnh không chứng minh không còn lỗi trong lô.

## 3. Rủi ro và giới hạn

- Hồ sơ: CSV chỉ kiểm tính nhất quán; không kiểm nội dung phiếu giấy hoặc độ đúng của ánh sáng/kịch bản trong video.
- DMS: I-017 cần sửa landmark do lóa theo B, trong khi I-018/I-019 cần sửa nhãn eye; không sửa hàng loạt theo EAR.
- OMS: 40 ảnh 1280×800, 264 bbox COCO XYWH đổi sang XYXY bằng `(x,y,x+w,y+h)` không phát hiện hình học không hợp lệ/vượt biên ở lần kiểm trước. Điều này không chứng minh box ôm sát, không thiếu đối tượng hoặc mask đúng pixel.
- Lô luyện còn 5 cờ bị tính nhầm, chủ yếu các ứng viên ghế trẻ em/seat và thiếu mask; các quy tắc nâng cao cần người kiểm kết luận. Không dùng đáp án CAB-L01 để quyết định nhãn CAB-B01.
- Code D đã sửa điều kiện có pose và không có vai nào Visible; báo thiếu pose không còn kéo theo cờ belt sai. D cập nhật hướng sửa theo ảnh cho toàn bộ 14 issue của mình.

## 4. Quyết định lô và điều kiện bàn giao

**Quyết định lô chính thức của nhóm: Hold (tạm giữ lô).** Hồ sơ QC đã hoàn thành đầy đủ; D đã kiểm chéo phần E (`ket-qua/qa/cross_review_D.json`), A đã kiểm chéo phần DMS của B, tích hợp toàn bộ vào `main`, chạy tái tạo xác nhận khớp 71/71 cờ (0 dòng lệch) và chốt quyết định **Hold** căn cứ các issue dưới đây:

- I-001–I-005: dấu hiệu định danh; I-006–I-010: thiếu/sai/không hợp lệ phiếu (gồm C021 đã rút); I-011/I-012: synthetic ở test và rò rỉ P002; I-013: thiếu độ phủ.
- I-014–I-031 và các issue OMS còn hiệu lực cần sửa nhãn đúng nguyên nhân; I-032 hợp lệ giữ nguyên, I-046 đã rút.
- Trong bài nộp giữ nguyên dữ liệu lab; ghi hành động khắc phục thay vì sửa dữ liệu gốc.
- D đã kiểm chéo số liệu Ô 4 với report sau tích hợp và xác nhận hoàn tất; A đã tích hợp toàn bộ lên `main` và đối chiếu lại đủ 46/46 issue, 14/14 cờ OMS mức cao, 8/8 unit tests PASS và 0 thay đổi ở dữ liệu gốc (`lo/`, `luyen/`). Nếu có thay đổi code/đầu vào về sau, phải chạy lại `report_CAB-B01.csv` và đối chiếu lại toàn bộ trước khi mở khóa lô.
