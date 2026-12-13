# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Biểu diễn trạng thái

`Reader` quản lý ba thành phần:

- `current`: mã bài đang đọc, ban đầu là `A100`.
- `back`: `deque(maxlen=5)`, bài cũ ở đầu và bài gần nhất ở cuối.
- `forward`: list dùng như ngăn xếp; đỉnh ngăn xếp ở cuối list.

Mã bài được kiểm tra bởi `check_code`: bỏ khoảng trắng ở hai đầu, đổi thành chữ hoa, rồi yêu cầu đúng mẫu `A` và ba chữ số.

## 2. Input / Output

| Chức năng | Input | Trường hợp thông thường | Trường hợp đặc biệt |
|---|---|---|---|
| Xem bài hiện tại | Lựa chọn `1` | In `Đang đọc: <mã>`; không đổi trạng thái | Không có lỗi dữ liệu |
| Mở bài | Lựa chọn `2`, sau đó là mã bài | Chuẩn hóa mã, chuyển `current` cũ vào `back`, đặt mã mới làm `current`, xóa `forward`; in `Đang đọc: <mã>` | Sai định dạng: `Lỗi: Mã bài phải có dạng A và 3 chữ số`; trùng bài hiện tại: `Lỗi: Bạn đang đọc bài <mã>`; cả hai trường hợp không đổi trạng thái |
| Quay lại | Lựa chọn `3` | Lấy phần tử cuối của `back` làm `current`, đẩy bài vừa rời vào `forward`; in bài mới | `back` rỗng: `Lỗi: Không có bài để quay lại` |
| Tiến tới | Lựa chọn `4` | Lấy phần tử cuối của `forward` làm `current`, đẩy bài vừa rời vào `back`; in bài mới | `forward` rỗng: `Lỗi: Không có bài để tiến tới` |
| Xem lịch sử | Lựa chọn `5`, chọn `1` (Quay lại) hoặc `2` (Tiến tới) | In danh sách theo thứ tự bài kế tiếp được mở đứng đầu, phân cách bằng dấu phẩy | Danh sách rỗng: in `(trống)`; lựa chọn menu phụ sai: `Lựa chọn không hợp lệ.`; không thay đổi hai cấu trúc lịch sử |
| Thoát | Lựa chọn `6` | In `Cảm ơn bạn đã đọc VnExpress!` và kết thúc | — |
| Lựa chọn menu chính sai | Lựa chọn không phải số hoặc ngoài `1-6` | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` rồi tiếp tục | Không làm chương trình dừng |

Các hàm nghiệp vụ `visit`, `go_back`, `go_forward`, `history` không đọc input và không in output; lỗi nghiệp vụ được báo bằng `ValueError` với nội dung quy định. `main.py` chịu trách nhiệm giao tiếp với người dùng và bắt lỗi để tiếp tục vòng lặp.

## 3. Luồng chương trình

1. Tạo `Reader` với `current = A100`, lịch sử rỗng.
2. In menu chính và đọc lựa chọn.
3. Với lựa chọn mở bài, chuẩn hóa/kiểm tra mã trước; nếu hợp lệ và khác bài hiện tại thì thêm bài hiện tại vào `back`, đổi bài và xóa `forward`.
4. Với Quay lại hoặc Tiến tới, kiểm tra lịch sử tương ứng không rỗng trước khi thay đổi trạng thái. Quay lại dùng `back.pop()` và Tiến tới dùng `forward.pop()`.
5. Với xem lịch sử, tạo một bản sao danh sách theo thứ tự cần hiển thị và chỉ in bản sao; không pop hay sửa cấu trúc nguồn.
6. Với dữ liệu hoặc lựa chọn sai, in thông báo đã định và quay về menu; với lựa chọn `6`, in lời cảm ơn và kết thúc.

## 4. Trạng thái sau từng thao tác

Quy ước: `back` hiển thị từ cũ đến mới; `forward` hiển thị từ đáy đến đỉnh ngăn xếp. Bảng theo các thao tác mẫu từ trạng thái khởi đầu, cùng các bước tiếp theo để minh họa giới hạn.

| Thao tác | `current` | `back` (cũ -> mới) | `forward` (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | A100 | [] | [] |
| Quay lại khi rỗng (lỗi) | A100 | [] | [] |
| Mở `a201` | A201 | [A100] | [] |
| Mở `A202` | A202 | [A100, A201] | [] |
| Mở lại `A202` (lỗi) | A202 | [A100, A201] | [] |
| Mở mã sai `B12` (lỗi) | A202 | [A100, A201] | [] |
| Quay lại | A201 | [A100] | [A202] |
| Quay lại | A100 | [] | [A202, A201] |
| Xem Tiến tới (không đổi trạng thái) | A100 | [] | [A202, A201] |
| Tiến tới | A201 | [A100] | [A202] |
| Mở bài mới `A305` | A305 | [A100, A201] | [] |
| Tiến tới khi rỗng (lỗi) | A305 | [A100, A201] | [] |
| Xem Quay lại (không đổi trạng thái) | A305 | [A100, A201] | [] |
| Mở A306, A307, A308, A309 | A309 | [A201, A305, A306, A307, A308] | [] |
| Quay lại liên tục | A308, rồi A307, A306, A305, A201 | [] | [A309, A308, A307, A306, A305] |

Khi `current` là A309, danh sách Quay lại hiển thị `A308, A307, A306, A305, A201`: bài cần mở tiếp theo nằm đầu. Sau khi quay lại hết, Tiến tới hiển thị theo chiều ngược lại, bắt đầu bằng A305.

## 5. Vì sao không xóa đầu list và cơ chế `deque(maxlen=5)`

Nếu dùng list thường và xóa bài cũ nhất bằng `del history[0]` khi danh sách đầy, các phần tử phía sau phải dịch vị trí. Việc này tốn `O(n)` mỗi lần xóa; thao tác xóa nhầm chỉ số hoặc xóa sau khi đã thêm cũng có thể làm mất bài vừa đọc thay vì bài cũ nhất.

`deque(maxlen=5)` giới hạn độ dài tự động. Khi đã có năm phần tử mà gọi `append(x)`, deque tự loại phần tử ở đầu (bài cũ nhất), rồi thêm `x` vào cuối. Vì vậy bài vừa rời khỏi `current` được giữ làm bài gần nhất và lịch sử không vượt quá năm phần tử.

## 6. Phân tích Big-O

Gọi `n` là số bài trong lịch sử (với `back` tối đa 5).

| Thao tác | Độ phức tạp | Ghi chú |
|---|---|---|
| Đọc `current` | `O(1)` | Truy cập thuộc tính |
| `check_code` / mở bài | `O(k)` | `k` là độ dài chuỗi mã; append vào deque là `O(1)` |
| Quay lại | `O(1)` | Pop cuối deque, append vào list |
| Tiến tới | `O(1)` | Pop cuối list, append vào deque |
| Xem lịch sử | `O(n)` thời gian, `O(n)` bộ nhớ | Tạo bản sao đảo thứ tự để không thay đổi dữ liệu gốc |
| Xóa `forward` khi mở bài | `O(n)` | Cần xóa toàn bộ các mục có thể tiến tới |

Không gian lưu lịch sử quay lại là `O(1)` do giới hạn cố định năm phần tử; `forward` dùng `O(m)` với `m` là số thao tác quay lại chưa bị xóa hoặc tiến tới.
