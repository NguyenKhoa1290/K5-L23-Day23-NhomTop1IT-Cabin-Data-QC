# Hồ sơ gói dữ liệu cabin GĐ2 — Ô 4: QC tự động (lô CAB-B01)

- **Nhóm:** NhomTop1IT (K5 · L23)
- **Người lập:** `<Họ tên E>` (tổng hợp), Nguyễn Đăng Khoa · `2A202603168` (Nhóm trưởng duyệt)
- **Ngày lập:** `<YYYY-MM-DD>`
- **Guideline đối chiếu:** Day21-DMS Gán nhãn và kiểm tra · Day22-OMS và kiểm tra · Day23-Hồ sơ & QC tự động
- **Report nguồn:** `ket-qua/report_CAB-B01.csv` (chạy từ commit cuối của `src/kiem_cabin.py`)

---

## 1. Máy quét gì

> *Lưu ý khi điền: toàn bộ con số "Số cờ" và "Cờ mức cao" phải khớp 100% với tệp `ket-qua/report_CAB-B01.csv` do phiên bản script trên fork tạo ra.*

| Phần | Số mục quét | Số cờ tổng | Cờ mức `cao` | Cờ mức `tb` / `thap` | Ghi chú quy tắc đã chạy |
| --- | --- | ---: | ---: | ---: | --- |
| Hồ sơ (`hoso`: manifest, phiếu, chia tập, ma trận) | `...` dòng manifest / `...` người / `...` phiếu | `...` | `...` | `...` | `danh_tinh`, TODO-1, TODO-2 *(+ tùy chọn nếu có)* |
| DMS (`dms`: frame, sự kiện, Bài 3) | `...` clip / `...` frame | `...` | `...` | `...` | Sự kiện cơ bản, TODO-3, TODO-4, TODO-5 *(+ tùy chọn nếu có)* |
| OMS (`oms`: Bài 1, 2, 4) | `...` ảnh / `...` nhãn COCO / `...` pose | `...` | `...` | `...` | Bài 1 cơ bản, TODO-6, TODO-7 *(+ tùy chọn nếu có)* |
| **Tổng cộng** | — | **`...`** | **`...`** | **`...`** | — |

### Thống kê chi tiết theo mã quy tắc (trích từ output `kiem_cabin.py`)
| Phần | Mã quy tắc (`quy_tac`) | Mức độ | Số cờ trên `CAB-B01` | Nhóm quy tắc |
| --- | --- | --- | ---: | --- |
| `hoso` | `...` | `...` | `...` | Bắt buộc / Nâng cao |
| `dms` | `...` | `...` | `...` | Bắt buộc / Nâng cao |
| `oms` | `...` | `...` | `...` | Bắt buộc / Nâng cao |

*(Nếu nhóm làm phần điểm cộng `+10`, ghi rõ từng nhóm quy tắc nâng cao đã cài, bằng chứng tìm được lỗi trên `CAB-B01` hoặc mẫu thử, mẫu hợp lệ đối chứng và giới hạn của quy tắc đó ở mục 3.)*

---

## 2. Người xem gì (Kiểm tay xác nhận cờ & kiểm mẫu ngoài cờ)

### 2.1. Xác nhận các cờ do máy báo (`ket-qua/issue_list.csv`)
- **Tổng số cờ đã mở xem và ghi nhận:** `...` cờ (yêu cầu ≥ 20 cờ).
- **Cách chọn mẫu:**
  - **OMS mức `cao`:** Mở xem **100%** toàn bộ cờ OMS mức `cao` do script sinh ra (`...` / `...` cờ).
  - **DMS:** Chọn mẫu đại diện `...` cờ từ các nhóm sự kiện↔frame, EAR và Bài 3 (mở đồ thị EAR bằng `xem.py ear` và frame bằng `xem.py dms`).
  - **Hồ sơ:** Đối chiếu trực tiếp `...` cờ trên các bảng `manifest.csv`, `phieu_dong_y.csv`, `chia_tap.csv`, `nguoi_tham_gia.csv`.
- **Kết quả phân loại:**
  - Số ca xác nhận là **lỗi thật (`loi_that`)**: `...`
  - Số ca xác nhận là **hợp lệ / cờ nhầm (`hop_le`)**: `...`
  - **Precision ước lượng trên mẫu đã kiểm:** `... / ... = ... %`

### 2.2. Kiểm tay mẫu NGOÀI CỜ (các mục KHÔNG bị script gắn cờ)
- **Số mục đã kiểm tra ngoài cờ:** `...` ảnh OMS + `...` clip/đoạn DMS + `...` dòng Hồ sơ (tổng `...` mục).
- **Cách chọn mẫu ngoài cờ:** `<ví dụ: chọn ngẫu nhiên theo phân tầng ánh sáng/phụ kiện/ghế...>`
- **Số lỗi phát hiện được ngoài cờ:** `...` lỗi (mô tả ngắn gọn từng lỗi nếu có: `...`).
- **Ước lượng tỷ lệ lỗi bỏ lọt:** `... / ... ≈ ... %`.

---

## 3. Rủi ro đã biết (Nói thật phần còn lọt và giới hạn script)

### 3.1. Các loại lỗi script KHÔNG thấy được
- **Hồ sơ:** `<ví dụ: nội dung phiếu đồng ý quét sai bản cứng ngoài CSV, lỗi nhập nhầm siêu dữ liệu light/scenario không mâu thuẫn chéo...>`
- **DMS:** `<ví dụ: hộp mặt lỏng/lệch nhẹ nhưng điểm vẫn nằm trong hộp, sai nhãn gaze giữa road/mirror/cluster không tạo sự kiện phone, lỗi ở đoạn ngắn hơn ngưỡng...>`
- **OMS:** `<ví dụ: box ôm lỏng/cắt sát thiếu chi tiết, bỏ sót hoàn toàn một vật thể (item) hoặc người không được gán nhãn, mặt nạ dây an toàn vẽ lệch nhẹ nhưng vẫn tồn tại và không đè cổ tay...>`

### 3.2. Các quy tắc còn báo nhầm (False Positive) & hướng khắc phục
- **Quy tắc `<tên mã quy tắc>`:** `<lý do hay báo nhầm — ví dụ: người đeo kính bị lóa làm EAR tụt tạm thời, mặt ngửa làm thứ tự dọc mắt/mũi/miệng đổi, child_seat trống không có trẻ...>` → **Cách xử lý / cải tiến:** `<nêu cụ thể>`.

---

## 4. Quyết định lô: Release / Hold / Rework

- **Quyết định của nhóm:** **`<CHỌN MỘT: Release | Hold | Rework>`**
- **Lý do (dẫn mã issue từ `ket-qua/issue_list.csv`):**
  1. **Về pháp lý / Hồ sơ (Ô 1–3):** `<ví dụ: phát hiện clip thật thiếu phiếu/phiếu rút/lộ danh tính/rò rỉ person_id giữa train-test — dẫn I-001, I-002...>`
  2. **Về chất lượng nhãn DMS & Bài 3:** `<ví dụ: lệch sự kiện với nhãn frame, EAR lệch nhãn mắt, đảo trái/phải landmark — dẫn I-00X...>`
  3. **Về chất lượng nhãn OMS (Bài 1, 2, 4):** `<ví dụ: thiếu mặt nạ dây chéo, mặt nạ phủ tay, lỗi pose/ghế — dẫn I-0XX...>`
- **Việc bắt buộc phải xong trước khi gửi khách / mở khóa lô:**
  1. `<Hành động 1 — gắn với người/bộ phận xử lý và nhóm mã issue>`
  2. `<Hành động 2>`
  3. `<Hành động 3 — tiêu chí chạy lại QC để chấp nhận Release>`
