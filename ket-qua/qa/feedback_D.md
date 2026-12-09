# Lịch sử feedback kiểm chéo OMS — 2026-12-09

**Đã được D xử lý tại 7ff2b56 và tích hợp vào E.** Nội dung bên dưới là lịch sử phát hiện trước khi sửa. Kết luận hiện tại nằm trong issue_list.csv: I-039 sửa belt unknown, I-040 sửa seat S3; I-046 đã rút. Bước D kiểm chéo Ô 4 của E vẫn cần xác nhận riêng.

Nguồn: báo cáo C tại `f77bbf2` trên `feat/c-bai3-ai`; code D hiện vẫn là `545a8ed`. C đã hoàn tất kiểm chéo và gửi feedback. Việc D đã xác nhận 15 cờ trước đó được giữ dấu nguồn; feedback mới này chưa có commit giải quyết.

## 1. Lỗi logic E đã tái hiện

Trong `tuychon_oms_nang_cao`, `vai_visible = all(...)`, sau đó `not vai_visible` được dùng để cờ `belt_khong_can_cu` với thông báo “cả hai vai không Visible”.

- **Dữ liệu thật của bài, ảnh 31/ann=206 (I-046):** không có skeleton pose, nhưng nhãn person là `belt=fastened`; mask diagonal ann=207 và lap ann=208 cùng ghế S3 vẫn tồn tại. Checker cờ thiếu căn cứ dây do `points` rỗng. Đây là thiếu dữ liệu điểm (đã có I-044 `thieu_pose`), không chứng minh trạng thái thực tế của hai vai hoặc dây. Không đổi belt thành unknown chỉ vì skeleton chưa có.
- **Ca biên tổng hợp E chạy trong bộ nhớ:** lấy pose của ảnh 38/ann=246, chỉ chuyển point 6 thành Occluded, giữ point 7 Visible. Checker vẫn báo “cả hai vai không Visible”. Điều này chứng minh điều kiện hiện tại cờ cả trường hợp một vai còn Visible. Ca tổng hợp không phải phát hiện mới trên ảnh 38 và không làm thay đổi dữ liệu đầu vào.

D cần phân biệt thiếu pose với trạng thái che khuất; đối chiếu guideline và feedback C về điều kiện không có vai nào Visible (`not any(...)`, sau khi có dữ liệu pose phù hợp). Thêm kiểm tra đúng ca một vai Visible và pose rỗng trước khi chốt.

## 2. Các kết luận/hướng sửa cần D chốt theo ảnh

| Ảnh | Dòng chung liên quan | Vấn đề cần đối chiếu |
| --- | --- | --- |
| 31 | I-044 `thieu_pose`, I-046 `belt_khong_can_cu` | Bổ sung pose và tách khỏi suy luận thiếu căn cứ belt. I-046 cần được giữ là cờ nhầm hoặc loại khỏi report sau khi sửa checker, theo kết quả D kiểm lại. I-044 vẫn là lỗi thiếu pose độc lập. |
| 33 | I-039 `thieu_mat_na`, I-047 `belt_khong_can_cu` | Annotation có hai vai Occluded, `belt=fastened`, không có mask theo ghế. C báo hướng sửa cũ chưa đúng; cần dựa ảnh để quyết giữ trạng thái belt hay sửa thuộc tính, tránh tự thêm mask khi chưa có bằng chứng nhìn thấy. |
| 38 | I-040 `thieu_mat_na` | Annotation có hai vai Visible, `belt=fastened`, không có mask theo ghế. C báo hướng sửa chưa đúng; D cần kiểm ảnh và chốt sửa thuộc tính belt hay bổ sung mask, không suy ra từ tọa độ một mình. |

E chưa thay kết luận kiểm ảnh của D bằng suy đoán. Các nhãn `loi_that` trong CSV ở những dòng liên quan còn là nhãn nguồn trước feedback; ghi chú đã đánh dấu đang chờ D chốt lại. Vì vậy chưa dùng 46/47 như precision kiểm tay cuối.

## 3. Bàn giao lại cho E và A

1. D sửa code, xác định từng cờ còn tồn tại và gửi kết luận/hành động cuối cho các dòng liên quan.
2. D cập nhật báo cáo cá nhân/issue nguồn, push nhánh và mở PR vào main (chưa thấy PR D tại lần kiểm tra này).
3. A review, tích hợp; E chạy lại report chính thức và đối chiếu 100% cờ OMS cao. Nếu cờ cũ biến mất thì ghi lịch sử/rút khỏi danh sách cờ cuối có giải thích; giữ mã B/C đã cấp, không tự đánh lại toàn bộ danh sách.
4. D kiểm chéo riêng issue list và Ô 4 của E. Phản hồi C → D chưa thay thế bước D → E.
