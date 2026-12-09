# Báo cáo cá nhân · Day 23

- **MSSV:** 2A202603161
- **Họ và tên:** Phạm Văn Hùng
- **Tên nhóm:** NhomTop1IT (K5 · L23)
- **Vai trò:** Thành viên B — DMS Sự kiện & EAR

## Phần việc và bằng chứng

1. **Quy tắc DMS đã cài đặt (`src/kiem_cabin.py`, nhánh `feat/b-dms-ear`, PR #1):**
   - `todo3_dms_su_kien_vs_frame` (TODO-3): đối chiếu hai chiều `events.csv` ↔ `frames.csv`.
     - `gia_tri_khong_hop_le`: nhãn `eye/mouth/head/gaze` ngoài `GIA_TRI`, kể cả ô trống, gộp frame liền nhau bằng `gop_frame`.
     - `chong_lan`: hai sự kiện cùng loại trong một clip giao nhau.
     - `su_kien_vs_frame`: `eyes_closed` chứa frame `eye=open`; `yawn`/`phone` có dưới 50% frame mang nhãn tương ứng.
     - `frame_thieu_su_kien`: dùng `runs()` tìm đoạn `closed` ≥ 16, `yawn` ≥ 30, `phone` ≥ 30 frame không có sự kiện cùng loại phủ ≥ 50%.
     - Tránh cờ trùng với checker có sẵn: sự kiện quá ngắn không xét `su_kien_vs_frame` (đã có `su_kien_qua_ngan`); sự kiện ghi ngược `end < start` vẫn tính là có sự kiện khi đo độ phủ (đã có `end_nho_hon_start`).
   - `todo4_dms_ear` (TODO-4): EAR từng mắt bằng `diem_dung_duoc` + `ear_mat`; mức "mắt mở" = trung vị EAR ở frame `eye=open` **của chính clip đó**; cờ `ear_vs_nhan` khi ≥ 5 frame liên tiếp `eye=open` mà EAR < 45% mức mở, xét riêng từng mắt rồi gộp đoạn chồng nhau.
   - Điểm cộng `tuychon_dms_mar_kich_ban`:
     - `mar_vs_nhan`: MAR > 0,5 trong ≥ 10 frame mà `mouth != yawn`. Ngưỡng 0,5 chọn từ phân bố thực tế: `yawn` ≈ 1,0; `talk` ≈ 0,16; `closed` ≈ 0,05.
     - `lech_kich_ban`: chỉ xét clip có nhãn DMS; chỉ cờ khi **cả** số sự kiện hợp lệ **và** số đoạn hành vi trong nhãn frame đều khác `su_kien_ky_vong` (nếu nhãn frame khớp kịch bản thì lỗi là thiếu sự kiện, đã có `frame_thieu_su_kien`). Bản đầu đếm cả clip không có nhãn DMS nên ra 62 cờ nhầm trên lô luyện; đã sửa còn 0.
   - **Kết quả trên `luyen/CAB-L01` (`cham_report.py`):** bắt đúng 3/3 lỗi DMS thuộc phần B (`ngap_lech`, `nham_khong_su_kien`, `nhan_mat_sai`), **0 cờ nhầm** ở phần DMS; `python -m unittest discover tests` 8/8 PASS. Sau khi gộp với code Hồ sơ của A: precision bắt buộc 100%, recall 73,1% (19/26), điểm script 33/40 (phần còn thiếu thuộc Bài 3 của C và OMS của D).
2. **Xác nhận bằng mắt & kiểm mẫu ngoài cờ trên `lo/CAB-B01`:**
   - Mở **12/12 cờ DMS** của report (10 cờ từ TODO-3/4/điểm cộng + 2 cờ checker có sẵn) bằng `xem.py ear` và `xem.py dms`; **12/12 là lỗi thật**, 0 cờ nhầm. Ảnh bằng chứng trong `ket-qua/issue/`:

     | Issue | Clip · đoạn | Quy tắc | Kết luận | Ảnh |
     | --- | --- | --- | --- | --- |
     | I-014 | cab_1001 · 286-348 | `su_kien_vs_frame` | Sự kiện yawn dòng 3 đặt lệch ~60 frame, sửa thành 226-288 | `dms_cab_1001_f320.png` |
     | I-015 | cab_1001 · 226-288 | `frame_thieu_su_kien` | Cùng gốc: đoạn ngáp thật không có sự kiện phủ | `dms_cab_1001_f250.png` |
     | I-016 | cab_1003 · 230-277 | `frame_thieu_su_kien` | Nhắm mắt 48 frame thiếu `eyes_closed` (kịch bản DMS-03 cần 2) | `dms_cab_1003_f250.png` |
     | I-017 | cab_1003 · 154-171 | `ear_vs_nhan` | **Landmark sai do lóa kính**, nhãn `open` đúng | `dms_cab_1003_f160.png` |
     | I-018 | cab_1004 · 70-109 | `su_kien_vs_frame` | Nhãn `eye` 92-109 ghi `open` nhưng mắt nhắm | `dms_cab_1004_f100.png` |
     | I-019 | cab_1004 · 92-109 | `ear_vs_nhan` | Cùng gốc: **nhãn sai**, EAR hai mắt ~0,05 | `dms_cab_1004_f100.png` |
     | I-020 | cab_1004 · 300-304 | `gia_tri_khong_hop_le` | Ô `gaze` trống 5 frame | `dms_cab_1004_f302.png` |
     | I-021 | cab_1007 · 156-185 | `chong_lan` | Dòng 10 trùng dòng 9, xoá dòng 10 | `dms_cab_1007_ear.png` |
     | I-022 | cab_1007 · 156-194 | `su_kien_vs_frame` | Cùng gốc: dòng 10 kéo sang frame mắt mở | `dms_cab_1007_f190.png` |
     | I-023 | cab_1008 · 124-175 | `mar_vs_nhan` | Ngáp thật (MAR ~1,0) bị ghi `talk/closed` | `dms_cab_1008_f150.png` |
     | I-024 | cab_1002 · 120-269 | `end_nho_hon_start` | Sự kiện phone ghi ngược start/end | `dms_cab_1002_ear.png` |
     | I-025 | cab_1005 · 141-146 | `su_kien_qua_ngan` | Chớp mắt 3 frame bị gán `eyes_closed` | `dms_cab_1005_f143.png` |

   - **Kiểm mẫu ngoài cờ:** xem đồ thị EAR/MAR + frame của **cab_1006** (không có cờ nào, 360 frame) và phần ngoài sự kiện bị cờ của **cab_1002** (360 frame). Không thấy lỗi lọt: cab_1006 có EAR giảm ~25% ở 120-185 do ngẩng đầu trước camera táp-lô (kịch bản DMS-06, nhãn `head=up` đúng); các lần chớp mắt ngắn đều được gán `closed` đúng, MAR luôn thấp. Ước lượng lỗi lọt DMS trên mẫu: 0/720 frame.
3. **Kiểm chéo:**
   - Đã kiểm chéo phần Bài 3 & `ket-qua/prompt_ai.md` của Thành viên C (nhánh `feat/c-bai3-ai`): gộp thử `main` + nhánh B + nhánh C không xung đột, lô luyện đạt precision bắt buộc 100% và recall 84,6% (22/26), riêng Bài 3 bắt 3/3 lỗi bắt buộc + 2/2 điểm cộng với 0 cờ nhầm; tự dựng lại 10 ca thử theo mô tả trong `prompt_ai.md` và chạy `todo5_bai3_cau_truc` ra đúng 5/5 cờ cho ca sai, 0/5 cờ cho ca đúng; đối chiếu cờ `thu_tu_doc` ở `cab_1006` 122-188 với đồ thị EAR và frame 160 mình đã mở (tài xế ngẩng đầu, `head=up`, camera táp-lô) và đồng ý đây là ca hợp lệ.

## Điều rút ra

- **Một ca cần kiểm tay điển hình:** cùng mã `ear_vs_nhan` nhưng hai clip cần sửa ở hai chỗ khác nhau. `cab_1003` 154-171 (I-017): chỉ EAR **mắt trái** tụt (~0,03) còn mắt phải vẫn ~0,22, trong khi `cab_1004` 92-109 (I-019): **cả hai mắt** cùng tụt về ~0,05.
- **Cách xác nhận và xử lý:** mở `xem.py ear` để so hai đường EAR, rồi `xem.py dms` tại frame giữa đoạn. Ở `cab_1003` f160 thấy đốm lóa trắng trên tròng kính trái, mắt thật vẫn mở → nhãn `eye=open` đúng, phải sửa điểm `mattrai` 14–21 (hoặc đánh Occluded), gửi Annotator Bài 3. Ở `cab_1004` f100 mắt nhắm thật → sửa nhãn `eye=closed`, giữ nguyên landmark và sự kiện, gửi Annotator DMS. Nếu chỉ nhìn mã cờ mà sửa nhãn ở cả hai ca thì `cab_1003` sẽ bị sửa sai. Đây cũng là lý do dùng ngưỡng theo từng clip: clip đeo kính `cab_1003` có mức mắt mở thấp hơn hẳn (~0,21 so với ~0,30), một ngưỡng chung 0,2 sẽ cờ nhầm 128/240 frame `eye=open` của clip này (ở `cab_1004` không đeo kính chỉ có 18/263 frame, đúng bằng đoạn nhãn sai).
- **Một lỗi DMS có thể bị bỏ lọt:** (1) nhắm mắt kéo dài dưới 16 frame hoặc `eye=half` lẽ ra là `closed` sẽ không bị `frame_thieu_su_kien` bắt; (2) `ear_vs_nhan` chỉ xét frame `eye=open`, nên mắt mở thật bị ghi `closed` không bị cờ; (3) nhãn `gaze` sai giữa `road/mirror/side` không có tín hiệu landmark nào để đối chiếu. Cách xử lý: kiểm mẫu ngẫu nhiên đồ thị EAR theo từng clip và bổ sung kiểm ngược "EAR cao mà `eye=closed`".

## Số liệu bàn giao chung sau tích hợp

Bản tích hợp A–D trên nhánh `feat/e-qa-report` tại `53af719` có **71 cờ: 29 hồ sơ, 19 DMS, 23 OMS, trong đó 14 OMS mức cao**. Danh sách có **46 issue hiệu lực**, khớp 46/46 và phủ 14/14 OMS cao; I-046 đã rút, không đánh lại các mã còn lại. Lô luyện bắt buộc P=92,86%, R=100%; 8/8 tests sẵn có PASS. Đây là số liệu chung do E tái tạo và tổng hợp; các chỉ số riêng của từng nhánh nêu ở trên là lịch sử phát triển, không phải report nộp cuối.

Bùi Văn Thắng đã kiểm 10 ảnh OMS ngoài cờ, không phát hiện lỗi; D đã kiểm chéo Ô 4 của E và xác nhận hoàn tất theo thông báo của Bùi Văn Thắng. Nguồn ghi nhận: `ket-qua/qa/cross_review_D.json`. Bàn giao nhóm trưởng tích hợp và nộp hồ sơ; mỗi thành viên tự nộp Ô 5 và URL fork trên LMS.
