# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603168
- **Họ và tên:** Nguyễn Đăng Khoa
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên A — Nhóm trưởng · Hồ sơ & Tích hợp Git

## Phần việc và bằng chứng

1. **Thiết lập dự án & điều phối nhóm:**
   - Quản lý fork public của nhóm (`K5-L23-Day23-NhomTop1IT-Cabin-Data-QC`), xây dựng tài liệu phân công chi tiết [HUONG_DAN_THANH_VIEN.md](../../HUONG_DAN_THANH_VIEN.md), điền khung [TEAM.md](../../TEAM.md) và tạo sẵn khuôn báo cáo Ô 4, khuôn `prompt_ai.md`, khuôn `issue_list.csv` và khuôn báo cáo cá nhân cho cả 5 thành viên.
   - Tích hợp code và chốt bản cuối `ket-qua/report_CAB-B01.csv`: Bản tích hợp A–D trên nhánh E sinh **71 cờ** (29 hồ sơ, 19 DMS, 23 OMS; 14 OMS cao). Lô luyện bắt buộc **precision 92,86%, recall 100%**; 8/8 tests sẵn có PASS. Report tái tạo: `ket-qua/report_CAB-B01.csv`; số liệu và dấu kiểm mã nguồn: `ket-qua/qa/current_summary.json`. E đã bàn giao bản hoàn thiện, D xác nhận kiểm chéo xong; bước tích hợp vào main thuộc bàn giao Git cuối..
2. **Cài đặt các quy tắc QC Hồ sơ (`src/kiem_cabin.py`):**
   - Tinh chỉnh `hoso_danh_tinh_co_ban`: tách mã `danh_tinh_ten` (dạng `Ho_Ten`) và `danh_tinh_gps` (yêu cầu chữ `GPS` đi kèm số tọa độ thực để không cờ nhầm `"GPS tắt"`).
   - Hoàn thành `todo1_hoso_phieu` (TODO-1): chỉ kiểm phiếu đối với `source == "real"` (bỏ qua 54 dòng `synth`), kiểm đủ 4 mã `thieu_phieu`, `phieu_khong_ton_tai`, `phieu_sai_nguoi`, `phieu_khong_hop_le` (đủ 6 ô tick, `nguoi_tick == "nguoi_tham_gia"`, `trang_thai == "hieu_luc"`) và bỏ lời gọi `hoso_thieu_phieu_co_ban` khỏi `main()`.
   - Hoàn thành `todo2_hoso_chia_tap_ma_tran` (TODO-2): bắt `synth_trong_test`, `ro_ri_nguoi` (một `person_id` xuất hiện ở nhiều tập) và `o_thieu` trên ma trận phủ `(phu_kien|light)` của clip thật so với `muc_tieu.json`.
   - Hoàn thành quy tắc điểm cộng `tuychon_danh_tinh_nang_cao`: bắt tên dạng chữ thường/slug (`danh_tinh_ten_nang_cao`), tọa độ không ghi chữ GPS (`danh_tinh_gps_nang_cao`) và biển số xe (`danh_tinh_bien_so`).
   - **Kết quả tự chấm trên `luyen/CAB-L01` (`cham_report.py`):** bắt đúng **11/11 lỗi Hồ sơ (100% Recall)** và **0 cờ nhầm (100% Precision)**; chạy `python -m unittest discover tests` đạt 8/8 PASS.
3. **Đối chiếu bảng Hồ sơ trên lô chấm `lo/CAB-B01` & lập Issue List:**
   - Rà soát thủ công toàn bộ **29 cờ Hồ sơ** trên 354 dòng `manifest.csv`, 56 dòng `phieu_dong_y.csv`, 354 dòng `chia_tap.csv` và 110 dòng `nguoi_tham_gia.csv`.
   - Ghi nhận **13 dòng issue đại diện (`I-001` → `I-013`)** trong `ket-qua/issue_list.csv`, bao quát đầy đủ các nguyên nhân gốc:
     - Lộ danh tính (`I-001`..`I-005`): `Nguyen_Van_An_ngap.mp4`, `tran.thi.binh_dms03.mp4`, `cab_2252.mp4`, `cab_2078.mp4`, `cab_2276.mp4` (`30A-512.34`).
     - Lỗi phiếu đồng ý (`I-006`..`I-010`): thiếu phiếu (`cab_2033.mp4`, `cab_2275.mp4`), phiếu sai người (`cab_2094.mp4`), phiếu đã rút `C021` (5 clip), thiếu ô tick `rut_lai` ở `C026` (5 clip), nhân viên tick hộ `C045` (4 clip).
     - Lỗi chia tập & độ phủ (`I-011`..`I-013`): 3 ảnh `synth` nằm ở `test` (`syn_0001..0003.png`), rò rỉ `P002` ở cả `train` và `test`, thiếu 3 ô ma trận nhóm `khau_trang` (`nang_gat` 0/10, `dem_ir` 7/10, `ham` 8/10).
4. **Kiểm chéo:**
   - Kiểm chéo phần DMS (TODO-3, TODO-4 và cờ DMS) của Thành viên B: B đã cung cấp 12 cờ DMS I-014–I-025, ảnh bằng chứng và báo cáo `2A202603161_PhamVanHung.md`. Đối chiếu tự động trong bản tích hợp xác nhận đủ 12 dòng khớp mã quy tắc/clip/khoảng frame; xem `ket-qua/qa/current_issue_report_check.csv`. Đây là bằng chứng đối chiếu chung do E tổng hợp, không bổ sung một xác nhận kiểm ảnh mới thay A..

## Điều rút ra

- **Cờ dễ báo nhầm cần kiểm tay và mẫu đối chứng:**
  - Nếu viết regex ngây thơ chỉ tìm chữ `GPS` hoặc bắt mọi dòng trống `consent_id`, script sẽ báo nhầm hàng loạt: trên `CAB-B01` có `cab_2019.mp4` ghi chú `"GPS tắt khi thu"` (hợp lệ, không lộ tọa độ) và **54 ảnh `source=synth`** có `consent_id` trống (hợp lệ vì không có người thật).
  - Tương tự, khi viết quy tắc bắt tên họ Việt Nam trong `ghi_chu`, nếu không tách riêng quy tắc slug (nối bằng `.`/`_`/`-`) với tên viết hoa có dấu cách, các từ thông thường trong cabin như `"camera trần"` rất dễ bị cờ nhầm thành họ `"Trần"`. Việc đối chiếu trực tiếp bảng CSV và test trên các ca đối chứng giúp giữ Precision phần Hồ sơ ở mức 100%.
- **Lỗi Hồ sơ có thể bị script bỏ lọt và cách xử lý:**
  - Script chỉ kiểm được tính nhất quán trên CSV, không thấy được lỗi sai lệch giữa bản scan phiếu đồng ý giấy/PDF với dữ liệu nhập tay vào `phieu_dong_y.csv`, hoặc lỗi nhập nhầm nhãn `light`/`scenario` trong `manifest.csv` nhưng vẫn đúng định dạng.
  - Cách xử lý: kết hợp kiểm tra mẫu đối chiếu ngẫu nhiên với dữ liệu gốc (video/ảnh và bản lưu phiếu) và yêu cầu giữ lô (**Hold / Rework**) cho đến khi gỡ bỏ toàn bộ 5 clip đã rút đồng ý (`C021`), xử lý triệt để 5 ca lộ PII, tách lại rò rỉ `P002` và chuyển `syn_0001..0003.png` ra khỏi tập `test`.

## Số liệu bàn giao chung sau tích hợp

Bản tích hợp A–D trên nhánh `feat/e-qa-report` tại `53af719` có **71 cờ: 29 hồ sơ, 19 DMS, 23 OMS, trong đó 14 OMS mức cao**. Danh sách có **46 issue hiệu lực**, khớp 46/46 và phủ 14/14 OMS cao; I-046 đã rút, không đánh lại các mã còn lại. Lô luyện bắt buộc P=92,86%, R=100%; 8/8 tests sẵn có PASS. Đây là số liệu chung do E tái tạo và tổng hợp; các chỉ số riêng của từng nhánh nêu ở trên là lịch sử phát triển, không phải report nộp cuối.

Bùi Văn Thắng đã kiểm 10 ảnh OMS ngoài cờ, không phát hiện lỗi; D đã kiểm chéo Ô 4 của E và xác nhận hoàn tất theo thông báo của Bùi Văn Thắng. Nguồn ghi nhận: `ket-qua/qa/cross_review_D.json`. Bàn giao nhóm trưởng tích hợp và nộp hồ sơ; mỗi thành viên tự nộp Ô 5 và URL fork trên LMS.
