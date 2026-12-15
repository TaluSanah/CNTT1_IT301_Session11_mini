# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Copilot trong VS Code (phiên này) | Chưa tạo link chia sẻ | Hỗ trợ Phần 2: điều phối trạm, tính tiền đệ quy, đo hiệu năng, sửa hàm lọc phiên và hoàn thiện menu; hỗ trợ điền phần phân tích kỹ thuật |

Lưu ý: Phần 1 được đánh dấu không dùng AI trong README của đề; các tệp `ctdl.py`, `lich_sac.py` và bài test cá nhân không được AI chỉnh sửa.

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `kwh` lần lượt 10 và 20 cho kết quả tổng 30; danh sách rỗng cho kết quả 0 | Hàm duyệt một lần, đáp ứng yêu cầu với các phiên có trường `kwh`. |
| ai_bo_phien_xong | Sửa | Hai phiên `"xong"` liên tiếp rồi một phiên `"dang_sac"`: cách xoá trong lúc duyệt có thể bỏ sót phiên `"xong"` thứ hai và làm đổi list gốc | Thay bằng lọc list mới trong `bo_phien_xong`, giữ nguyên list đầu vào và chỉ duyệt một lần. |
| ai_dem_luot | Giữ | `["A", "B", "A"]` cho `[("A", 2), ("B", 1)]` | Kết quả đúng thứ tự xuất hiện đầu tiên; độ phức tạp O(n²) chấp nhận được cho dữ liệu báo cáo nhỏ của bài. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Trong `ai_bo_phien_xong`, mã gốc gọi `ds_phien.remove(phien)` ngay trong vòng `for phien in ds_phien`. Với hai phiên `"xong"` đứng cạnh nhau, sau khi xoá phiên đầu, phiên kế tiếp dịch sang vị trí vừa duyệt nhưng iterator chuyển tiếp, nên phiên `"xong"` đó bị bỏ qua; danh sách đầu vào cũng bị sửa ngoài ý muốn. Kiểm tra bằng dữ liệu trạng thái `["xong", "xong", "dang_sac"]` làm lộ cả hai vấn đề. Bản sửa `bo_phien_xong` dùng list comprehension để trả về các phiên chưa xong mà không đụng vào danh sách ban đầu.

Link chia sẻ cuộc trò chuyện Copilot: bổ sung nếu cần nộp link riêng.
