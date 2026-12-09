# Quy tắc QC nhờ trợ lý AI viết · Day 23

- **Nhóm:** NhomTop1IT
- **Người thực hiện chính:** Thành viên C (`<MSSV_C>` — `<Họ tên C>`)
- **Người kiểm chéo:** Thành viên B (`<MSSV_B>` — `<Họ tên B>`)
- **Quy tắc chọn thử nghiệm:** `<Ví dụ: todo5_bai3_cau_truc — kiểm tra đảo trái/phải & occ_va_out Bài 3>`

> *Cam kết quy định: Chỉ cung cấp schema tên cột, đoạn code và dòng tọa độ đã giả danh hóa; tuyệt đối không dán ảnh mặt, video hoặc dữ liệu ngoài bộ lab vào trợ lý AI.*

---

## 1. Prompt đủ 4 phần gửi cho trợ lý AI

1. **Dữ liệu vào (schema, cột, đơn vị):**
   ```text
   <Ghi rõ tên tệp, tên cột, kiểu dữ liệu, đơn vị (ví dụ 30 fps, start/end tính cả hai đầu...)>
   ```
2. **Quy tắc (chép chính xác từ guideline, không để AI tự đoán):**
   ```text
   <Chép rõ quy ước guideline, mã quy tắc trong docs/ma-quy-tac.md, điều kiện cờ>
   ```
3. **Kết quả ra (định dạng report):**
   ```text
   Gọi hàm flag(phan, doi_tuong, vi_tri, quy_tac, muc, bai, chi_tiet) để xuất ra ket-qua/report_CAB-B01.csv.
   <Nêu rõ giá trị từng cột phan, doi_tuong, vi_tri, quy_tac, muc, bai>
   ```
4. **Ràng buộc kỹ thuật:**
   ```text
   Chỉ dùng thư viện chuẩn Python (csv, math, statistics, collections); mỗi quy tắc ngắn gọn; không đọc ảnh/video; gộp frame liên tiếp bằng gop_frame().
   ```

---

## 2. Code AI sinh ra và phần nhóm đã kiểm tra / chỉnh sửa

### 2.1. Bản nháp AI viết
```python
# <Dán đoạn code ban đầu do AI sinh ra>
```

### 2.2. Những chỗ nhóm phải sửa sau khi đọc kỹ và chạy thử
- **Chỗ sửa 1:** `<Mô tả lỗi logic / sai biên / sai định dạng vi_tri hoặc mã quy tắc AI viết nhầm và cách sửa>`
- **Chỗ sửa 2:** `<...>`

---

## 3. Kết quả thử trước khi tin (5 ca SAI cố ý · 5 ca ĐÚNG)

### 3.1. Bộ thử 5 ca SAI cố ý (kỳ vọng: ra đủ **5/5 cờ**)
| STT | Mô tả dữ liệu đầu vào (đã giả danh hóa) | Kỳ vọng (`quy_tac`, `vi_tri`) | Kết quả script chạy thực tế | Đạt? |
| ---: | --- | --- | --- | --- |
| 1 | `<ca sai 1>` | `<mã, vị trí>` | `<kết quả>` | Đạt / Chưa |
| 2 | `<ca sai 2>` | `<mã, vị trí>` | `<kết quả>` | Đạt / Chưa |
| 3 | `<ca sai 3>` | `<mã, vị trí>` | `<kết quả>` | Đạt / Chưa |
| 4 | `<ca sai 4>` | `<mã, vị trí>` | `<kết quả>` | Đạt / Chưa |
| 5 | `<ca sai 5>` | `<mã, vị trí>` | `<kết quả>` | Đạt / Chưa |

- **Tổng số cờ sinh ra trên 5 ca sai:** `... / 5`

### 3.2. Bộ thử 5 ca ĐÚNG đối chứng (kỳ vọng: ra **0/5 cờ**)
| STT | Mô tả dữ liệu hợp lệ (gồm cả ca biên dễ cờ nhầm) | Kỳ vọng | Kết quả script chạy thực tế | Đạt? |
| ---: | --- | --- | --- | --- |
| 1 | `<ca đúng 1>` | `0 cờ` | `<kết quả>` | Đạt / Chưa |
| 2 | `<ca đúng 2>` | `0 cờ` | `<kết quả>` | Đạt / Chưa |
| 3 | `<ca đúng 3>` | `0 cờ` | `<kết quả>` | Đạt / Chưa |
| 4 | `<ca đúng 4>` | `0 cờ` | `<kết quả>` | Đạt / Chưa |
| 5 | `<ca đúng 5>` | `0 cờ` | `<kết quả>` | Đạt / Chưa |

- **Tổng số cờ sinh ra trên 5 ca đúng:** `... / 5` (phải bằng `0`)

---

## 4. Kết luận
- Tóm tắt mức độ tin cậy của quy tắc sau khi tích hợp vào `src/kiem_cabin.py` và chạy kiểm chứng trên `luyen/CAB-L01` (`Recall`/`Precision` của mã quy tắc này).
