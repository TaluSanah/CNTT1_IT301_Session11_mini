# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Vũ Lê Minh Hiếu
- **Lớp:** CNTT1
- **Link repository:** (https://github.com/TaluSanah/CNTT1_IT301_Session11_mini/blob/main/voltgo_mini_project)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD Ryzen 7 H 255 w/ Radeon 780M Graphics; Windows 11 Home; Python 3.14.6

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue`, mỗi hàng có `head`, `tail`, `_size` | Thêm cuối O(1), lấy đầu O(1) | Giữ đúng FIFO, không cần dịch chuyển phần tử | `list.pop(0)` O(n) do phải dời các phần tử còn lại |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` và bộ đếm `_lien_tiep` | Chọn hàng, cập nhật bộ đếm O(1) | Đảm bảo tối đa 3 xe ưu tiên liên tiếp khi hàng thường có xe | Duyệt/tìm xe mỗi lần gọi là không cần thiết |
| Xe rời hàng chờ (FR-07) | Duyệt các node của `LinkedQueue` | Tìm và bỏ xe O(n) | Xoá được xe ở giữa mà không chuyển toàn bộ hàng sang cấu trúc khác | Mảng/list đòi hỏi dịch chuyển O(n) và không cải thiện độ phức tạp |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` giữ thứ tự lịch; hai `LinkedStack` lưu thao tác | Đẩy/lấy thao tác khỏi stack O(1); sửa danh sách O(n) xấu nhất | Stack thể hiện tự nhiên thao tác gần nhất trước; list giữ thứ tự hiển thị | Chỉ dùng một stack không tách được lịch sử hoàn tác và làm lại |
| Danh sách 5 xe vừa gọi (FR-06) | `deque(maxlen=5)` | Thêm cuối O(1), tự loại xe cũ nhất khi vượt 5 | Giới hạn kích thước đúng 5 và thêm xe gần nhất ở cuối | List cần tự xoá đầu O(n) |
| Tính tiền theo bậc (FR-08) | Bảng giá dạng list các cặp (giới hạn, đơn giá), xử lý đệ quy | O(b) thời gian, O(b) stack với b là số bậc | Tách phép tính theo từng bậc, đáp ứng yêu cầu dùng đệ quy | Vòng lặp không đáp ứng yêu cầu bài |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới qua `tail` và cập nhật số phần tử, không duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Lấy `head` và chuyển `head` sang node kế tiếp. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt tối đa n node để tìm giá trị và nối lại liên kết. |
| LichSac.huy_lich | O(n) | Tìm biển số trong danh sách lịch và xoá phần tử tại vị trí tìm được. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Khôi phục xe vào đúng vị trí trong list có thể phải dịch chuyển các phần tử phía sau. |
| TramSac.xe_den | O(n) | Cần tìm biển số trùng trong hai hàng trước khi thêm xe; thao tác enqueue sau đó O(1). |
| TramSac.goi_xe | O(1) | Chọn hàng dựa trên trạng thái/bộ đếm, dequeue và cập nhật deque/bộ đếm đều O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
Chưa có số đo đáng tin cậy: cần hoàn thành Phần 1 (LinkedQueue) rồi chạy chức năng 10 trên máy nộp.
Hãy dán bảng thực tế ở đây sau khi chạy; không dùng số đo giả lập.

```

Nhận xét: so sánh các dòng có n tăng gấp đôi sau khi đo. `list.pop(0)` cần dời các phần tử còn lại nên tổng thời gian dự kiến tăng gần theo n²; `LinkedQueue.dequeue()` và `deque.popleft()` có chi phí mỗi lần lấy gần O(1), nên tổng thời gian dự kiến tăng gần theo n. Với lượng xe lớn, nên ưu tiên cấu trúc hàng đợi có lấy đầu O(1); cần thay phần “dự kiến” bằng nhận xét từ số đo của máy nộp.

Kết luận định tính: `list.pop(0)` phù hợp dữ liệu nhỏ nhưng kém hiệu quả khi hàng dài. `LinkedQueue` đáp ứng mục tiêu học tập và có thao tác lấy đầu O(1). `deque` cũng có thao tác đầu O(1), đồng thời được dùng cho danh sách tối đa 5 xe gần đây. Số đo thực tế có thể dao động theo máy và cần được ghi cùng cấu hình chạy.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với dữ liệu phiên có trường `kwh` hợp lệ | O(n) thời gian, O(1) bộ nhớ phụ | Duyệt mỗi phiên đúng một lần và cộng dồn. |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất | Xoá phần tử khỏi list ngay khi đang duyệt làm dịch chuyển phần tử và có thể bỏ qua phiên `"xong"` đứng liền nhau; đồng thời làm thay đổi list đầu vào. |
| ai_dem_luot | Đúng về thứ tự và số lượt | O(n²) thời gian, O(u) bộ nhớ với u biển số khác nhau | Mỗi biển số lại tạo danh sách để tìm trùng và gọi `count`, nhưng vẫn giữ thứ tự xuất hiện đầu tiên. |

`bo_phien_xong` được viết lại bằng một lần lọc tạo list mới: O(n) thời gian, không sửa `ds_phien`.
