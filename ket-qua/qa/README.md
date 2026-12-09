# Bằng chứng QA — bản sau tích hợp D

Nguồn số liệu hiện tại là `ket-qua/report_CAB-B01.csv`, sinh từ checker A–D tích hợp trên nhánh E với bản D `7ff2b56`. **71 cờ, 23 OMS, 14 OMS cao, 46 issue hiệu lực**. Xem current_summary.json để biết dấu kiểm SHA-256 của mã nguồn.

## Tái tạo kết quả

```powershell
python src/kiem_cabin.py lo/CAB-B01 --out ket-qua/report_CAB-B01.csv
python src/kiem_cabin.py luyen/CAB-L01 --out r_luyen.csv
python src/cham_report.py r_luyen.csv luyen/dap_an_CAB-L01.csv
python -m unittest discover tests
```

Lô luyện bắt buộc P=92,86%, R=100%; 8 tests PASS. Báo cáo chấm tại grade_current_CAB-L01.txt.

## Tệp bằng chứng

- current_summary.json, validation_summary.json: số liệu checker tích hợp và độ phủ issue.
- current_issue_report_check.csv, issue_report_check.csv: 46/46 issue khớp, 14/14 OMS cao bao phủ.
- retired_I-046.json: lịch sử cờ nhầm ảnh 31/ann=206 đã được rút, không tái dùng mã.
- hoso_crosscheck.csv, hoso_outside_sample.csv: kiểm chéo 13 issue A và 10 dòng hồ sơ ngoài cờ.
- oms_outside_review.csv, ngoai_co/: 10 ảnh đã được Bùi Văn Thắng kiểm và báo không có lỗi; người xác nhận đã được ghi. E kiểm lại cả 10 vẫn ngoài cờ sau tích hợp D.
- dms_outside_scope_check.csv: khoảng ứng viên không bị cờ chung; không tính là bằng chứng B đã xem hết các khoảng. Báo cáo B có kết quả định tính, không dùng tỷ lệ 0/720 frame cho toàn nhóm.
- feedback_D.md: lịch sử feedback đã được D xử lý tại 7ff2b56; xem kết luận kiểm ảnh mới trong issue_list.csv.
- sources.json: nguồn code/tài liệu, hash CSV C chính thức (bản gốc trong local/ bị Git bỏ qua).
- report_*_preview.csv, snapshot_summary.json, grade_CAB-L01.txt: đầu ra phụ từ các hàm tại commit cố định, không thay thế report chính thức. Kết quả mới đã khớp theo nội dung dòng với report tích hợp.

## Bàn giao

D đã kiểm chéo Ô 4 với report và xác nhận hoàn tất qua thông báo của Bùi Văn Thắng. A tiếp nhận nhánh E để tích hợp và nộp hồ sơ. Các số liệu lịch sử 47 issue, 15 OMS cao, 24 OMS và report thiếu D 51 cờ không còn dùng. Đầu vào lab được giữ nguyên; hành động sửa trong issue list là đề xuất khắc phục, không phải nhãn đầu vào đã sửa.
