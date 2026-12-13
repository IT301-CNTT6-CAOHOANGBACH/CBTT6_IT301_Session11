# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

Mỗi yêu cầu thanh toán được lưu dưới dạng tuple `(mã yêu cầu, số điện thoại, số tiền)`. Hàng đợi đang chờ dùng `collections.deque`: thêm ở cuối bằng `append()` và xử lý từ đầu bằng `popleft()`.

| Chức năng | Input | Output khi hợp lệ | Dữ liệu không hợp lệ / biên |
|---|---|---|---|
| Xem hàng đợi | Không có | In từng yêu cầu theo FIFO, theo dạng `mã \| số điện thoại \| số tiền`; cuối danh sách in tổng số yêu cầu | Hàng đợi rỗng vẫn in `Đang chờ: 0 yêu cầu`. Chỉ đọc dữ liệu, không lấy phần tử khỏi hàng đợi. |
| Gửi yêu cầu | Chuỗi số điện thoại và chuỗi số tiền | Chuẩn hóa khoảng trắng đầu/cuối, tạo mã kế tiếp, thêm yêu cầu vào cuối hàng đợi và in xác nhận | Điện thoại phải có đúng 10 chữ số ASCII và bắt đầu bằng `0`; sai báo `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Số tiền phải là số nguyên từ 1.000 đến 50.000.000, gồm cả hai giới hạn; sai báo `Số tiền phải là số nguyên từ 1.000 đến 50.000.000`. Dữ liệu sai không được thêm vào hàng đợi hoặc làm tăng số mã đã cấp. |
| Xử lý yêu cầu | Số nguyên dương `k` | Lấy tối đa `k` yêu cầu ở đầu hàng đợi, in xác nhận theo FIFO | `k` rỗng, không phải số nguyên, bằng 0 hoặc âm báo `Số yêu cầu phải là số nguyên dương`. Nếu hàng đợi rỗng báo `Không có yêu cầu đang chờ`. Nếu `k` lớn hơn số đang chờ, chỉ xử lý các yêu cầu hiện có. |
| Đo hiệu năng | Không có; chương trình dùng `n = 20.000`, `40.000`, `80.000` | In thời gian lấy hết hàng đợi của list, `LinkedQueue`, deque và bộ nhớ list/deque ở 80.000 phần tử | Mỗi cấu trúc được dựng trước khi tính giờ. Dữ liệu đầu vào có cùng số phần tử; thời gian tạo cấu trúc và in bảng không tính vào kết quả. |
| Thoát | Lựa chọn `5` | In `MoMo cảm ơn bạn!` và kết thúc | Lựa chọn ngoài `1` đến `5` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu. |

Ban đầu có đúng bốn yêu cầu, mã từ `YC00001` đến `YC00004`. Bộ đếm mã đã cấp được giữ độc lập với số phần tử còn chờ, vì vậy mã không bị dùng lại sau khi xử lý.

## 2. Luồng chương trình

### Menu chính

1. Tạo hàng đợi mẫu bằng `make_queue()`.
2. Hiển thị menu và nhận lựa chọn.
3. Chọn 1 để duyệt hàng đợi và hiển thị FIFO mà không thay đổi nó.
4. Chọn 2 để nhận điện thoại, số tiền; gọi hàm nghiệp vụ kiểm tra và gửi yêu cầu. Bắt lỗi dữ liệu ở giao diện CLI và in thông báo.
5. Chọn 3 để nhận `k`; gọi hàm xử lý và in các yêu cầu đã lấy. Khi đầu vào sai, in lỗi và tiếp tục vòng lặp.
6. Chọn 4 để chạy phép đo và in bảng kết quả cùng bộ nhớ.
7. Chọn 5 để kết thúc. Mọi lựa chọn khác đều báo lỗi và quay lại menu.

### Gửi yêu cầu

```text
Nhận điện thoại và số tiền dạng chuỗi
Loại khoảng trắng hai đầu
Nếu điện thoại không đủ 10 chữ số ASCII hoặc không bắt đầu bằng 0: báo lỗi
Nếu số tiền không phải số nguyên hoặc ngoài [1.000, 50.000.000]: báo lỗi
Tăng bộ đếm mã, tạo mã YC + 5 chữ số
Thêm tuple yêu cầu vào cuối deque và trả tuple đó
```

### Xử lý yêu cầu

```text
Chuyển k sang số nguyên; nếu không hợp lệ hoặc k <= 0: báo lỗi
Nếu deque rỗng: báo không có yêu cầu đang chờ
Lặp tối đa min(k, số yêu cầu đang chờ) lần:
    lấy phần tử đầu bằng popleft()
    thêm phần tử vừa lấy vào danh sách kết quả
Trả danh sách đã xử lý theo đúng thứ tự
```

### Đo hiệu năng

Với từng kích thước `n`, tạo trước list, `LinkedQueue` và deque chứa cùng `n` số nguyên. Sau đó lần lượt bấm giờ riêng việc lấy hết phần tử ở đầu bằng `pop(0)`, `dequeue()` và `popleft()`. Dùng `timeit.default_timer()` (đồng hồ độ phân giải cao của Python), đổi giây sang mili giây. Bộ nhớ được đo độc lập với `sys.getsizeof()` trên cấu trúc chứa 80.000 số nguyên; không tính bộ nhớ của các đối tượng số nguyên.

## 3. Phân tích Big-O

| Cách cài đặt | Lấy một phần tử từ đầu | Lấy hết `n` phần tử |
|---|---:|---:|
| `list.pop(0)` | O(n) do phải dời các phần tử phía sau | O(n²) |
| `LinkedQueue.dequeue()` | O(1) | O(n) |
| `deque.popleft()` | O(1) | O(n) |

Mỗi lần gọi `list.pop(0)`, Python phải dịch chuyển các tham chiếu còn lại để lấp vị trí đầu vừa trống. Khi lấy hết hàng đợi, tổng số tham chiếu phải dịch chuyển xấp xỉ `(n-1) + (n-2) + ... + 1`, nên thời gian tăng theo O(n²). `LinkedQueue` cập nhật con trỏ `head`, còn deque tối ưu thao tác ở hai đầu; mỗi lần lấy đầu chỉ cần công việc hằng số, do đó lấy hết `n` phần tử là O(n).

## 4. Kết quả đo thực tế

Máy đo: Python 3.12.3, Windows 10 (10.0.19045). Kết quả dưới đây là một lần đo thực tế; đơn vị thời gian là mili giây.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | 627.374 | 2.999 | 0.762 |
| 40.000 | 2,270.154 | 6.020 | 1.503 |
| 80.000 | 9,262.786 | 14.427 | 3.054 |

Trong bảng dùng dấu phẩy để phân tách hàng nghìn và dấu chấm làm dấu thập phân. Khi `n` tăng gấp đôi từ 20.000 lên 40.000, thời gian tăng khoảng 3,62 lần với list, 2,01 lần với `LinkedQueue`, và 1,97 lần với deque. Từ 40.000 lên 80.000, các mức tăng tương ứng khoảng 4,08 lần, 2,40 lần và 2,03 lần. Kết quả thể hiện rõ xu hướng bậc hai của list; thời gian hai cách còn lại tăng gần tuyến tính, sai khác do chi phí cố định và dao động của hệ thống.

Deque nhanh nhất trong lần đo này. `LinkedQueue` phải thực hiện thêm logic Python và truy cập các node; deque được cài đặt tối ưu bên trong Python. `list.pop(0)` chậm hơn rõ rệt do dịch chuyển số lượng tham chiếu lớn sau mỗi lần lấy đầu. Kết quả tuyệt đối thay đổi theo CPU, bộ nhớ, phiên bản Python, tải nền và môi trường ảo hóa; nên so sánh xu hướng/độ phức tạp thay vì kỳ vọng các máy có cùng số đo.

## 5. So sánh bộ nhớ

Với 80.000 số nguyên trên máy đo, `sys.getsizeof()` trả về:

| Cấu trúc | Bộ nhớ cấu trúc |
|---|---:|
| list | 640.056 byte |
| deque | 660.760 byte |

Đây là kích thước của vùng chứa, không bao gồm các đối tượng số nguyên. List trong lần đo này dùng ít hơn deque khoảng 20.704 byte. Kích thước có thể thay đổi theo phiên bản Python và cách cấu trúc cấp phát/giữ chỗ. Dù deque tốn thêm một lượng nhỏ bộ nhớ chứa, chênh lệch này đổi lấy thao tác lấy phần tử đầu hiệu quả và ổn định.

## 6. LinkedQueue và deque

| Tiêu chí | `LinkedQueue` tự cài | `collections.deque` |
|---|---|---|
| Tốc độ | Enqueue/dequeue O(1), nhưng mỗi thao tác đi qua mã Python và node | Thao tác ở hai đầu O(1), thường nhanh hơn nhờ triển khai tối ưu bên trong Python |
| Bộ nhớ | Cần một node Python riêng cho mỗi phần tử cùng các tham chiếu `value`/`next` | Lưu phần tử trong cấu trúc khối; trong phép đo này cấu trúc deque lớn hơn list khoảng 20 KB, nhưng không có một đối tượng node Python riêng cho mỗi phần tử |
| Độ phức tạp triển khai | Phải quản lý `head`, `tail`, kích thước và các trường hợp rỗng | API đơn giản: `append()` và `popleft()` |
| Bảo trì | Dễ phát sinh lỗi con trỏ hoặc lỗi cập nhật trạng thái khi sửa | Ít mã tự quản lý, dễ đọc và giảm bề mặt lỗi |
| Phù hợp thực tế | Hữu ích để học cấu trúc liên kết hoặc khi cần hành vi tùy biến | Phù hợp hơn cho hàng đợi FIFO thông thường trong ứng dụng Python |

## 7. Kết luận

MoMo nên dùng `collections.deque` cho hàng đợi thanh toán FIFO. Thao tác `append()` và `popleft()` có độ phức tạp O(1), thời gian lấy hết hàng đợi tăng gần tuyến tính, đồng thời API ngắn và ít lỗi bảo trì hơn so với cấu trúc liên kết tự cài. List có thể tiết kiệm một ít bộ nhớ trong phép đo này nhưng `pop(0)` làm tổng thời gian tăng theo O(n²), không phù hợp khi số yêu cầu lớn. `LinkedQueue` giữ vai trò minh họa và đối chiếu, còn deque là lựa chọn cân bằng tốt cho hiệu năng và độ tin cậy.
