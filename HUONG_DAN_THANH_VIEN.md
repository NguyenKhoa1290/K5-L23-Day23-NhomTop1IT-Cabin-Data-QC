# Hướng Dẫn Phân Công Thành Viên · Day 23 (Cabin Data QC)

- **Nhóm:** NhomTop1IT
- **Lớp / Level:** K5 · L23
- **Fork public của nhóm:** https://github.com/NguyenKhoa1290/K5-L23-Day23-NhomTop1IT-Cabin-Data-QC
- **Nhóm trưởng:** Thành viên **A** — Nguyễn Đăng Khoa (`2A202603168`)

Tài liệu này quy định rõ phần việc, mã quy tắc, cách kiểm tra và tệp nộp của từng thành viên từ **A đến E** để cả nhóm làm song song, ít xung đột Git và đạt tối đa điểm theo [RUBRIC.md](RUBRIC.md).

---

## 1. Cài đặt chung (Cả 5 thành viên đều làm trước khi bắt đầu)

1. Clone repo fork về máy và mở terminal tại thư mục gốc:
   ```powershell
   git clone https://github.com/NguyenKhoa1290/K5-L23-Day23-NhomTop1IT-Cabin-Data-QC.git
   cd K5-L23-Day23-NhomTop1IT-Cabin-Data-QC
   ```
2. Tạo và kích hoạt môi trường Python 3.10+, cài thư viện:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   python -m pip install opencv-python
   ```
   *(Nếu PowerShell chặn `Activate.ps1`, thay `python` bằng `.\.venv\Scripts\python.exe`.)*
3. Chạy thử bản gốc trên lô luyện `luyen/CAB-L01` để xác nhận môi trường hoạt động:
   ```powershell
   python src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
   python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
   python src/xem.py ear luyen/CAB-L01 cab_9002
   python src/xem.py dms luyen/CAB-L01 cab_9002 85
   python src/xem.py oms luyen/CAB-L01 9
   ```
4. **Quy ước Git tránh xung đột:**
   - Mỗi người làm trên nhánh riêng: `feat/a-hoso`, `feat/b-dms-ear`, `feat/c-bai3-ai`, `feat/d-oms`, `feat/e-qa-report`.
   - Khi viết hàm mới, khuyến khích viết vào mô-đun riêng trong `src/` (hoặc chỉ sửa đúng hàm `todo*` được giao trong `src/kiem_cabin.py`) rồi tạo Pull Request để **Nhóm trưởng (A)** review và merge vào `main`.
   - **Tuyệt đối không sửa** bất kỳ dữ liệu đầu vào nào trong `lo/CAB-B01/` và `luyen/CAB-L01/`.
   - **Tuyệt đối không dán ảnh mặt / video / thông tin cá nhân thật** vào trợ lý AI.

---

## 2. Công việc cụ thể của từng thành viên

### Thành viên A — Nguyễn Đăng Khoa (`2A202603168`) · Nhóm trưởng · Hồ sơ & Tích hợp Git
- **Người kiểm chéo phần việc của A:** Thành viên **E**
- **A kiểm chéo phần việc của:** Thành viên **B**

**Việc cần làm:**
1. **Quản lý repo & phân công:**
   - Thu thập MSSV + Họ tên thật của cả 5 người, cập nhật đầy đủ vào [TEAM.md](TEAM.md).
   - Review và merge code từ B, C, D vào `src/kiem_cabin.py`.
2. **Code Hồ sơ trong `src/kiem_cabin.py`:**
   - **TODO-1 (`todo1_hoso_phieu`):**
     - Chỉ kiểm phiếu cho dòng `source == "real"` (`synthetic` không cần phiếu).
     - Kiểm tra `consent_id` có trống không (`thieu_phieu`), có tồn tại trong `phieu_dong_y.csv` không (`phieu_khong_ton_tai`), có khớp `person_id` không (`phieu_sai_nguoi`).
     - Kiểm tra phiếu hợp lệ (`phieu_khong_hop_le`): đủ 6 ô tick (`muc_dich`, `du_lieu`, `thoi_han`, `rut_lai`, `lien_he`, `don_vi`), `nguoi_tick == "nguoi_tham_gia"`, `trang_thai != "da_rut"`.
     - **Quan trọng:** Sau khi hoàn thành TODO-1, **bỏ lời gọi `hoso_thieu_phieu_co_ban`** khỏi vòng lặp trong `main()`.
   - **TODO-2 (`todo2_hoso_chia_tap_ma_tran`):**
     - `synth_trong_test`: `source == "synthetic"` nhưng `split == "test"` (`doi_tuong = tên file`, `vi_tri = "split"`).
     - `ro_ri_nguoi`: cùng `person_id` xuất hiện ở cả `train` và `test` (`doi_tuong = person_id`, `vi_tri = "split"`).
     - `o_thieu`: đếm clip **thật (`source == "real"`)** theo `(phu_kien của person_id, light)` so với `muc_tieu.json["muc_tieu_moi_o"]` (`doi_tuong = "ma_tran"`, `vi_tri = "<phu_kien>|<light>"`).
   - *(Điểm cộng +2,5đ)* **`tuychon_danh_tinh_nang_cao`**: bắt tên dạng chữ thường có họ phổ biến (`danh_tinh_ten_nang_cao`), tọa độ không có chữ GPS (`danh_tinh_gps_nang_cao`), biển số dạng `30A-512.34` (`danh_tinh_bien_so`); **không** cờ chuỗi kiểu `"GPS tắt"`.
3. **Kiểm tay & đóng góp Issue list (sau khi chạy `CAB-B01`):**
   - Mở trực tiếp các file trong `lo/CAB-B01/hoso/` để xác nhận **5–6 cờ Hồ sơ** (cả `loi_that` và trường hợp hợp lệ nếu có).
   - Gửi các dòng xác nhận cho **E** theo cấu trúc cột của [ket-qua/issue_list.csv](ket-qua/issue_list.csv), trong đó cột bằng chứng ghi rõ: `<tên bảng> · <khóa dòng> · cột <tên cột>`.
4. **Đóng gói & soát nộp cuối cùng:**
   - Chạy lại script bản cuối để tạo `ket-qua/report_CAB-B01.csv` và chạy `python -m unittest discover tests`.
   - Kiểm tra toàn bộ Checklist ở Mục 4 trước khi chốt nộp.

---

### Thành viên B — DMS Sự kiện & EAR
- **Người kiểm chéo phần việc của B:** Thành viên **A**
- **B kiểm chéo phần việc của:** Thành viên **C**

**Việc cần làm:**
1. **Code DMS trong `src/kiem_cabin.py`:**
   - **TODO-3 (`todo3_dms_su_kien_vs_frame`):**
     - `gia_tri_khong_hop_le`: kiểm nhãn `eye`, `mouth`, `head`, `gaze` của từng frame có nằm trong `GIA_TRI` (`src/cabin_chuan.py`) không; gộp frame liên tiếp bằng `gop_frame`.
     - `chong_lan`: hai sự kiện cùng `event` trong cùng clip có khoảng `[start, end]` giao nhau.
     - `su_kien_vs_frame`: sự kiện `eyes_closed` có bất kỳ frame `eye == "open"`; sự kiện `yawn` hoặc `phone` có `< 50%` số frame mang nhãn `mouth == "yawn"` / `gaze == "phone"`.
     - `frame_thieu_su_kien`: dùng `runs()` tìm đoạn liên tiếp `eye == "closed"` ≥ 16 frame, `mouth == "yawn"` ≥ 30 frame, `gaze == "phone"` ≥ 30 frame nhưng không có sự kiện cùng loại phủ ≥ 50% độ dài đoạn.
   - **TODO-4 (`todo4_dms_ear`):**
     - Dùng `diem_dung_duoc` và `ear_mat` tính EAR riêng cho `mattrai` và `matphai`.
     - Tính mức mắt mở **riêng cho từng clip** = trung vị EAR tại các frame `eye == "open"` của chính clip đó (không dùng ngưỡng cứng 0.2 cho mọi người).
     - Cờ `ear_vs_nhan` cho đoạn liên tiếp ≥ 5 frame có `eye == "open"` mà EAR < 45% mức mở (xét riêng từng mắt, gộp/tránh trùng).
   - *(Điểm cộng +2,5đ)* **`tuychon_dms_mar_kich_ban`**:
     - `mar_vs_nhan`: đoạn ≥ 10 frame có MAR cao nhưng `mouth != "yawn"`.
     - `lech_kich_ban`: số sự kiện thực tế khác `su_kien_ky_vong` trong `kich_ban.csv` (cờ cấp clip, `vi_tri = ""`).
2. **Tự chấm trên lô luyện:**
   - Kiểm tra độ phủ của các mã `su_kien_vs_frame`, `frame_thieu_su_kien`, `gia_tri_khong_hop_le`, `chong_lan`, `ear_vs_nhan` bằng `cham_report.py`.
3. **Kiểm tay & đóng góp Issue list (sau khi chạy `CAB-B01`):**
   - Dùng lệnh `python src/xem.py ear lo/CAB-B01 <clip>` và `python src/xem.py dms lo/CAB-B01 <clip> <frame>` để xác nhận **5–6 cờ DMS** (phân biệt rõ *nhãn sai* hay *landmark sai do lóa kính / góc mặt*).
   - Cắt/lưu ảnh bằng chứng vào `ket-qua/issue/` (ví dụ `ket-qua/issue/I-00X_dms_<clip>_f<frame>.png`) và gửi dòng chi tiết cho **E**.
   - **Kiểm mẫu ngoài cờ:** Chọn **1–2 clip/đoạn DMS KHÔNG bị script cờ**, mở đồ thị EAR + vài frame để xem có lỗi lọt không và báo số liệu cho **E** đưa vào Ô 4.

---

### Thành viên C — DMS Bài 3 (Facial Landmark 50) & Quy tắc nhờ AI
- **Người kiểm chéo phần việc của C:** Thành viên **B**
- **C kiểm chéo phần việc của:** Thành viên **D**

**Việc cần làm:**
1. **Code Bài 3 trong `src/kiem_cabin.py`:**
   - **TODO-5 (`todo5_bai3_cau_truc`):** Với mỗi `(clip, frame)`:
     - `trung_point_id`: lặp `point_id` trong cùng `(clip, frame)`.
     - `thieu_skeleton`: toàn bộ điểm của một skeleton trong `SKELETON` không có dòng nào.
     - `occ_va_out`: có điểm đồng thời `occluded == "1"` và `outside == "1"`.
     - `dao_trai_phai`: tính **theo ảnh** — trung bình `x` của `mattrai` (14–21) phải `<` `matphai` (22–29), và `longmaytrai` (0–4) phải `<` `longmayphai` (5–9).
     - Gộp các frame liền nhau bằng `gop_frame()` để xuất `vi_tri = "a-b"`.
   - *(Điểm cộng +2,5đ)* **`tuychon_bai3_vi_tri`**:
     - `diem_ngoai_hop`: điểm Visible nằm ngoài hộp mặt (`face_x1..y2`).
     - `nhay_diem`: skeleton nhảy > 10% bề rộng mặt giữa 2 frame liên tiếp.
     - `thu_tu_doc`: thứ tự dọc `y(mắt) < y(mũi) < y(miệng)` (mức `thap`).
2. **Phụ trách chính `ket-qua/prompt_ai.md` (10 điểm Rubric):**
   - Hoàn thiện tệp [ket-qua/prompt_ai.md](ket-qua/prompt_ai.md) theo đúng 4 phần (Dữ liệu vào, Quy tắc chép từ guideline, Kết quả ra, Ràng buộc).
   - Chọn 1 quy tắc cụ thể (ví dụ `todo5_bai3_cau_truc` hoặc `todo4_dms_ear`), thiết kế **5 ca SAI cố ý** (script phải bắt đủ 5/5 cờ) và **5 ca ĐÚNG** (script phải ra 0/5 cờ).
   - Ghi lại đầy đủ: prompt đã dùng, kết quả chạy thử từng ca, và những lỗi/điểm yếu phải sửa từ code AI sinh ra.
3. **Kiểm tay & đóng góp Issue list (sau khi chạy `CAB-B01`):**
   - Dùng `python src/xem.py dms lo/CAB-B01 <clip> <frame>` xác nhận **4–5 cờ Bài 3**, lưu ảnh cắt vào `ket-qua/issue/` và gửi dòng kết quả cho **E**.

---

### Thành viên D — OMS (Bài 1, Bài 2 Mặt nạ dây, Bài 4 Pose)
- **MSSV:** `2A202603121`
- **Họ và tên:** `Trinh Xuan Toan`
- **Người kiểm chéo phần việc của D:** Thành viên **C**
- **D kiểm chéo phần việc của:** Thành viên **E**

**Việc cần làm:**
1. **Code OMS trong `src/kiem_cabin.py`:**
   - **Lưu ý quy ước Day 23:** Đọc vùng ghế từ `lo/.../oms/so_do_ghe.json` (camera trần nhìn về sau nên S1, S3 ở bên phải ảnh); **không** cờ `can_review=true` của `age=child`.
   - **TODO-6 (`todo6_bai2_mat_na`):**
     - `thieu_mat_na`: box `person` có `belt == "fastened"` nhưng ghế `seat` đó không có annotation `seatbelt` với `part == "diagonal"`.
     - `mat_na_phu_tay`: cổ tay (pose point `10` hoặc `11`) trạng thái Visible nằm bên trong polygon mặt nạ dây chéo (`part == "diagonal"`).
     - `mat_na_trung`: hai mặt nạ `seatbelt` trong cùng ảnh có vùng giao `> 30%` diện tích mặt nạ nhỏ hơn (vẽ polygon ra mask nhị phân bằng `PIL.ImageDraw` + `numpy`).
   - **TODO-7 (`todo7_bai4_pose`):**
     - `thieu_pose`: box `person` không có skeleton nào trong `pose_points.csv`.
     - `pose_occ_out`: có điểm pose đồng thời `occluded == "1"` và `outside == "1"`.
     - `pose_thieu_scope`: có `< 6` điểm Visible (khi vẫn còn ít nhất 1 mốc đầu `1–5`) nhưng `scope != "UNCERTAIN_SCOPE"`.
     - `pose_dao_lr`: L = trái ảnh = số lẻ → kiểm `x(7) < x(6)` (vai) và `x(13) < x(12)` (hông). **Không kiểm cổ tay** (khoanh tay là hợp lệ).
   - *(Điểm cộng +2,5đ)* **`tuychon_oms_nang_cao`**:
     - `seat_theo_hong`: trung điểm hông `12–13` rơi vào vùng ghế khác `seat` (đối chiếu `so_do_ghe.json`).
     - `belt_khong_can_cu`: `belt == "fastened"` nhưng cả hai vai (6, 7) không Visible.
     - `ghe_tre_lech`: `person` nằm trong box `child_seat` nhưng khác `seat`.
     - `ghe_tre_khong_tre`: `child_seat` không có `person` `age == "child"` kèm theo (mức `thap`).
2. **Kiểm tay OMS mức `cao` (Bắt buộc theo Rubric 25đ):**
   - Dùng `python src/xem.py oms lo/CAB-B01 <image_id>` mở ảnh xác nhận **toàn bộ cờ OMS mức `cao`** trong `report_CAB-B01.csv` (phối hợp chia nửa với **E** nếu số lượng nhiều).
   - Lưu ảnh cắt vào `ket-qua/issue/` và điền đủ thông tin gửi **E** tổng hợp.

---

### Thành viên E — QA Tổng hợp · Issue List · Ô 4 & Quyết định lô
- **Người kiểm chéo phần việc của E:** Thành viên **D**
- **E kiểm chéo phần việc của:** Thành viên **A**

**Việc cần làm:**
1. **Kiểm thử & theo dõi chỉ số trên `luyen/CAB-L01`:**
   - Sau khi A, B, C, D có bản code đầu tiên, chạy `cham_report.py` kiểm tra bảng lỗi thiếu (False Negative) và báo nhầm (False Positive) từng mã quy tắc để báo lại đúng người phụ trách tinh chỉnh (mục tiêu `CAB-L01`: Recall ≥ 85%, Precision ≥ 75%).
2. **Đồng kiểm tay OMS & Kiểm mẫu ngoài cờ (`CAB-B01`):**
   - Chia cùng **D** mở xác nhận để đảm bảo **100% cờ OMS mức `cao`** đều được xem ảnh và đưa vào `issue_list.csv`.
   - **Kiểm mẫu ngoài cờ (bắt buộc cho Ô 4):** Chọn mở ngẫu nhiên tối thiểu 5–10 ảnh OMS và một số dòng Hồ sơ **KHÔNG bị script cờ** để kiểm tra xem có lỗi bị bỏ lọt không (ví dụ box lỏng, nhãn thiếu hẳn, gán nhầm thuộc tính), ghi lại số liệu ước lượng lỗi lọt.
3. **Chuẩn hóa `ket-qua/issue_list.csv` (25 điểm Rubric):**
   - Gom dòng xác nhận từ A, B, C, D, E vào [ket-qua/issue_list.csv](ket-qua/issue_list.csv).
   - Đảm bảo: **≥ 20 cờ đã xác nhận**, đủ **toàn bộ cờ OMS mức `cao`**, đánh mã liên tục `I-001`, `I-002`..., xóa dòng ví dụ mẫu, đường dẫn ảnh tương đối đúng (`ket-qua/issue/...`), phân biệt rõ `loi_that` và trường hợp hợp lệ, đủ điều khoản guideline & hành động khắc phục.
4. **Viết chính Ô 4 trong [report/team/group_report.md](report/team/group_report.md) (20 điểm Rubric):**
   - Điền bảng thống kê khớp **từng con số** với `ket-qua/report_CAB-B01.csv`.
   - Tổng hợp precision ước lượng từ cờ đã mở, kết quả kiểm mẫu ngoài cờ, rủi ro/hạn chế của script.
   - Cùng nhóm trưởng **A** và cả nhóm chốt quyết định lô (**Release / Hold / Rework**) kèm dẫn chứng mã `I-xxx` cụ thể.

---

## 3. Việc bắt buộc của CẢ 5 THÀNH VIÊN (A, B, C, D, E)

Mỗi thành viên tự hoàn thành 3 đầu mục sau trước hạn nộp:

1. **Báo cáo cá nhân trên GitHub (`report/team/<MSSV>_<HoTen>.md`):**
   - Mở file khuôn tương ứng đã tạo sẵn trong `report/team/` (`MSSV_B_HoTen.md` → `MSSV_E_HoTen.md`; riêng Thành viên A đã tạo sẵn `2A202603168_NguyenDangKhoa.md`), điền đầy đủ thông tin, phần việc + bằng chứng cụ thể và điều rút ra.
   - Đổi tên file thành đúng định dạng `<MSSV>_<HoTen>.md` (không dấu, dùng gạch dưới, ví dụ `23001234_NguyenVanA.md`), commit và push lên fork.
2. **Tự chấm Ô 5 nộp RIÊNG trên LMS (5 điểm):**
   - Sao chép [mau/tu_cham.csv](mau/tu_cham.csv) thành `local/tu_cham_<MSSV>.csv`.
   - Điền đầy đủ cột `diem_1_den_3`, `bang_chung (1 câu)` và `viec_cu_the_truoc_Day24` cho cả 6 dòng kỹ năng.
   - **KHÔNG push lên GitHub** (`.gitignore` đã chặn `local/` và `tu_cham_*.csv`). Tải trực tiếp file này lên mục nộp riêng Ô 5 của Day 23 trên LMS.
3. **Nộp URL fork public trên LMS:**
   - Mỗi thành viên tự đăng nhập tài khoản LMS cá nhân và nộp link:
     `https://github.com/NguyenKhoa1290/K5-L23-Day23-NhomTop1IT-Cabin-Data-QC`

---

## 4. Checklist soát bài của Nhóm trưởng (Thành viên A) trước khi chốt nộp

- [ ] [TEAM.md](TEAM.md) đã điền đủ tên thật, MSSV, phần việc và người kiểm chéo của 5 thành viên.
- [ ] `src/kiem_cabin.py` hoàn thành `TODO-1` → `TODO-7`, đã **bỏ** `hoso_thieu_phieu_co_ban` trong `main()`, dùng đúng mã quy tắc trong [docs/ma-quy-tac.md](docs/ma-quy-tac.md).
- [ ] Chạy `cham_report.py` trên `luyen/CAB-L01`: đạt mục tiêu Recall ≥ 80% (khuyến nghị ≥ 85%), Precision ≥ 70% (khuyến nghị ≥ 75%).
- [ ] Chạy `python -m unittest discover tests` đều PASS.
- [ ] Chạy lại đúng lệnh cuối cùng trước khi commit cuối:
      `python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv`
- [ ] `ket-qua/issue_list.csv` có ≥ 20 cờ đã xác nhận, **đủ 100% cờ OMS mức `cao`** trong `report_CAB-B01.csv`, không còn dòng ví dụ, mọi ảnh trong `ket-qua/issue/` đều tồn tại đúng đường dẫn.
- [ ] `ket-qua/prompt_ai.md` đủ 4 phần prompt + đủ kết quả thử 5 ca sai (5 cờ) và 5 ca đúng (0 cờ).
- [ ] `report/team/group_report.md` (Ô 4) có số liệu khớp 100% với `ket-qua/report_CAB-B01.csv`, có kiểm mẫu ngoài cờ, rủi ro và quyết định lô dẫn đúng mã `I-xxx`.
- [ ] Trong `report/team/` có đủ 5 báo cáo cá nhân đúng tên `<MSSV>_<HoTen>.md` và **không còn** file khuôn `MSSV_*_HoTen.md` thừa.
- [ ] Kiểm tra `git status`: không sửa dữ liệu trong `lo/` và `luyen/`, không commit file tạm (`r_luyen.csv`, `xem_*.png`, `tu_cham_*.csv`).
- [ ] Nhắc cả 5 thành viên tự nộp URL fork public + tệp `local/tu_cham_<MSSV>.csv` lên LMS trước hạn.
