# Bằng chứng QA trước tích hợp — 2026-12-09

Đây là dữ liệu QA tạm của E, không thay thế `ket-qua/report_CAB-B01.csv` cuối.

## Nguồn cố định

- A: `16ccbcb07641aadc00d53d871dd62da0a96b6360`
- B: `a188f69b1e7f10f53364d2866d0f15148b409f40`
- C: `3d440bb1ebb6209e602cb0646fc9ad9f0c192b37`
- D: `545a8edb933b4207f49836fe1888e98b8944a576`

`src/qa_snapshot.py` nạp riêng mỗi checker, gọi đúng nhóm hàm được giao A/B/C/D và gộp các dòng đầu ra. Mỗi namespace có FLAGS riêng; các hàm cơ bản DMS/OMS chỉ gọi một lần. Kiểm tra `cabin_chuan.py` và `cham_report.py` trùng với snapshot trước khi chạy. Không merge hoặc sửa code checker.

Chạy lại từ gốc repo sau khi fetch các commit:

```powershell
python -X utf8 -B src/qa_snapshot.py --sources ket-qua/qa/sources.json
python -X utf8 -B -m unittest discover tests
```

Lệnh snapshot chỉ tái tạo report, log chấm và snapshot_summary. Các bảng kiểm issue/hồ sơ và mẫu kiểm được lập cho trạng thái 47 issue hiện tại; phải đối chiếu lại khi nguồn thay đổi. Tests sẵn có chỉ chạy trên checker hiện tại của nhánh, chưa chứng minh code sau merge.

## Tệp kết quả

| Tệp | Ý nghĩa |
| --- | --- |
| sources.json | Commit nguồn, phạm vi và nguồn xác nhận A–D |
| report_CAB-L01_preview.csv | Tổng đầu ra trên lô luyện |
| report_CAB-B01_preview.csv | 72 cờ tạm trên lô chấm |
| grade_CAB-L01.txt | Chấm tổng snapshot: P bắt buộc 92,86%, R 100% |
| grade_A_hoso.txt | A: 11/11 lỗi, 0 cờ nhầm |
| snapshot_summary.json | Số cờ và SHA-256 report để đối chiếu lần chạy |
| issue_report_check.csv | 47/47 dòng khớp report và có đường dẫn bằng chứng hợp lệ |
| hoso_crosscheck.csv | Giá trị nguồn đối chiếu 13 issue A |
| hoso_outside_sample.csv | 10 dòng ngoài cờ, kết quả đối chiếu nhất quán CSV |
| dms_outside_scope_check.csv | Phạm vi ứng viên không bị cờ DMS sau gộp A–D; chờ B đối chiếu mẫu đã xem |
| feedback_D.md | Feedback kiểm chéo C → D và hai trường hợp E tái hiện, chờ D xử lý |
| oms_outside_review.csv | 10 mẫu ảnh ngoài cờ, chờ người xem điền kết quả |
| ngoai_co/ | 10 ảnh có nhãn dựng bằng src/xem.py để người kiểm mở |
| validation_summary.json | Độ phủ OMS cao, số ảnh, kiểm kích thước và hình học bbox |

COCO bbox là XYWH pixel, đổi XYXY qua x+w, y+h; 40 ảnh 1280×800 và 264 bbox không phát hiện vượt biên/diện tích không dương. Không có dữ liệu YOLO trong phép kiểm này. Kiểm hình học không chứng minh nhãn đúng về nội dung.

## Hạn chế và cách chốt

- Không có đáp án CAB-B01; không tính recall CAB-B01 từ danh sách issue.
- Cờ cùng nguyên nhân và mẫu chọn có chủ đích không phải lỗi độc lập hoặc mẫu ngẫu nhiên đại diện.
- OMS ngoài cờ đang chờ kiểm tay. B đã báo kết quả DMS trong báo cáo cá nhân, nhưng cần chốt lại khoảng ngoài cờ sau khi thêm quy tắc C. Không dùng 0/720 frame như tỷ lệ ngoài cờ chung, và không tính 400 frame ứng viên E lọc là đã kiểm tay.
- CSV chính thức của C đã được nhận và lưu nguyên bản tại `local/issue_rows_C_gui_E.csv` (Git bỏ qua). Hash SHA-256 nằm trong `sources.json`; nội dung xác nhận được lưu trong issue list và C-001–C-007 được ánh xạ thành I-026–I-032.
- C đã hoàn tất kiểm chéo D và báo các vấn đề chưa được sửa tại commit D hiện tại. Nhãn nguồn 46 lỗi thật/1 hợp lệ chưa phải kết quả xác nhận cuối sau feedback này.
- Sau khi A tích hợp, chạy checker chuẩn để sinh `ket-qua/report_CAB-B01.csv`, so với bản tạm và kiểm lại 100% OMS cao. Cập nhật lại Ô 4 và tất cả số liệu còn thay đổi.
