# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Xem các bưu cục | Không có | In số thứ tự, tên và số bưu phẩm của từng bưu cục | Bưu cục rỗng vẫn hiển thị với số lượng 0 |
| Nhận bưu phẩm | Số bưu cục (str), mã (str), giờ nhận (str) | Thêm cặp (giờ, mã) vào cuối danh sách; in mã đã chuẩn hóa và tên bưu cục | Kiểm tra số bưu cục trước; mã phải có dạng VP và 4 chữ số; mã không trùng toàn hệ thống; giờ hợp lệ; giờ mới không sớm hơn giờ cuối |
| Xem bảng kê chung | Không có | In danh sách đã trộn theo giờ và tổng số bưu phẩm, phép so sánh | Danh sách rỗng cho kết quả rỗng và 0 phép so sánh; không làm thay đổi danh sách gốc |
| Lọc theo khung giờ | Giờ bắt đầu, giờ kết thúc (str, HH:MM) | In các bưu phẩm có giờ nằm trong đoạn đóng [bắt đầu, kết thúc] | Giờ sai định dạng/ngoài miền; giờ bắt đầu muộn hơn giờ kết thúc; không có kết quả thì in thông báo riêng |
| Thoát | Lựa chọn menu 5 | In “Tạm biệt!” và kết thúc vòng lặp | Lựa chọn khác 1–5 in thông báo không hợp lệ và tiếp tục menu |

## 2. Luồng chương trình

1. Khởi tạo dữ liệu các bưu cục bằng `make_offices()`.
2. Hiển thị menu và nhận lựa chọn.
3. Nếu chọn 1, duyệt các bưu cục và in số lượng bưu phẩm.
4. Nếu chọn 2, lần lượt nhận số bưu cục, mã và giờ; gọi `add_parcel()`. Nếu dữ liệu không hợp lệ, bắt `ValueError` và in `Lỗi: ...`, không kết thúc chương trình.
5. Nếu chọn 3, gọi `merge_all()`, in các dòng kết quả và tổng số phép so sánh.
6. Nếu chọn 4, nhận giờ bắt đầu/kết thúc, gọi `in_window()` và in kết quả hoặc thông báo không có dữ liệu. Lỗi được thông báo và menu vẫn hoạt động.
7. Nếu chọn 5, in lời chào tạm biệt và thoát. Các lựa chọn còn lại được thông báo không hợp lệ.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

### Giải thuật

- Khởi tạo `result` là danh sách rỗng và bộ đếm phép so sánh bằng 0.
- Duyệt từng bưu cục theo thứ tự xuất hiện.
- Dùng `merge_two(result, parcels)` để trộn hai danh sách đã tăng dần theo giờ.
- Cộng số phép so sánh của lần trộn vào tổng.
- Sau khi duyệt hết bưu cục, trả về danh sách kết quả mới và tổng phép so sánh.

### Lưu đồ dạng bước

```text
Bắt đầu
   |
result = [], comparisons = 0
   |
Duyệt từng bưu cục theo thứ tự
   |
Trộn result với danh sách bưu cục hiện tại
   |
Cộng số phép so sánh
   |
Còn bưu cục? ---- Có ----> Trở lại bước trộn
   |
  Không
   |
Trả về result và comparisons
   |
Kết thúc
```

### Chạy tay trên dữ liệu mẫu

**Ban đầu:** `result = []`, số phép so sánh = 0.

| Bước | Bưu cục được trộn | Kết quả sau khi trộn (giờ – mã) | So sánh lần này | Lũy kế |
|---|---|---|---:|---:|
| 1 | Cầu Giấy | 07:10–VP1001, 08:40–VP1004, 10:05–VP1007 | 0 | 0 |
| 2 | Hà Đông | 07:10–VP1001, 07:10–VP1002, 08:40–VP1004, 09:00–VP1005, 10:05–VP1007 | 4 | 4 |
| 3 | Long Biên | 06:55–VP1003, 07:10–VP1001, 07:10–VP1002, 08:40–VP1004, 08:40–VP1006, 09:00–VP1005, 10:05–VP1007, 11:30–VP1008 | 7 | 11 |

Kết quả cuối có 8 bưu phẩm và 11 phép so sánh.

## 4. Quy định cùng giờ

Trong `merge_two`, điều kiện `left[i][0] <= right[j][0]` chọn phần tử bên trái khi hai giờ bằng nhau. `merge_all` trộn các bưu cục theo đúng thứ tự ban đầu. Vì kết quả đã trộn từ các bưu cục trước luôn nằm ở bên trái, bưu phẩm của bưu cục đứng trước được giữ trước bưu phẩm cùng giờ của bưu cục đứng sau.

Phép trộn tạo danh sách mới, chỉ đọc các danh sách đầu vào nên không sửa dữ liệu của bưu cục. Khi chỉ có một bưu cục, thao tác trộn từ danh sách rỗng vẫn tạo ra list mới.

## 5. Chi phí khi có k bưu cục

Giả sử mỗi bưu cục có m bưu phẩm. Sau khi trộn bưu cục thứ nhất, lần trộn tiếp theo xử lý xấp xỉ 2m phần tử; lần thứ ba xấp xỉ 3m phần tử; cứ tiếp tục như vậy đến lần thứ k xấp xỉ km phần tử.

Tổng số phần tử được chép qua các lần trộn có cỡ:

`m(2 + 3 + ... + k) = O(k² · m)`

Nếu tính cả bước đầu tiên, tổng vẫn có bậc `O(k² · m)`. Cách trộn lần lượt phù hợp yêu cầu bài tập và tận dụng danh sách đã có thứ tự, nhưng chi phí sao chép tăng theo số bưu cục.

Một cách khác ít tốn hơn là dùng hàng đợi ưu tiên (min-heap): đưa phần tử đầu của mỗi bưu cục vào heap, liên tục lấy phần tử có giờ nhỏ nhất rồi đưa phần tử kế tiếp của chính bưu cục đó vào heap. Cách này có độ phức tạp khoảng `O(N log k)` với N là tổng số bưu phẩm, và cần quy tắc phụ theo thứ tự bưu cục để xử lý các giờ bằng nhau.
