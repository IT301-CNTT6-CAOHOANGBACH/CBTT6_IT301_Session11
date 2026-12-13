# Phân tích và thiết kế: soạn tin Zalo

# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output của sáu chức năng

| Chức năng | Input | Output khi thành công | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem tin nhắn | Lựa chọn `1` | `Tin nhắn: <nội dung>` | Khi không có từ nào, nội dung là `(trống)`. |
| 2. Gõ một từ | Lựa chọn `2`, sau đó là một chuỗi | Thêm từ đã bỏ khoảng trắng hai đầu vào cuối; in nội dung mới | Chuỗi rỗng, chỉ có khoảng trắng, chứa khoảng trắng bên trong hoặc dài hơn 20 ký tự báo `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự`. |
| 3. Xóa từ cuối | Lựa chọn `3` | Xóa và thông báo từ vừa xóa cùng nội dung mới | Nếu tin nhắn rỗng, báo `Lỗi: Tin nhắn đang trống`. |
| 4. Hoàn tác | Lựa chọn `4` | Khôi phục trạng thái trước thao tác gần nhất và thông báo thao tác đã hoàn tác | Nếu không có thao tác, báo `Lỗi: Không có thao tác để hoàn tác`. Hoàn tác đến hết sẽ hiển thị `(trống)`. |
| 5. Làm lại | Lựa chọn `5` | Thực hiện lại thao tác vừa hoàn tác và thông báo thao tác | Nếu không có thao tác, báo `Lỗi: Không có thao tác để làm lại`. Gõ hoặc xóa mới xóa toàn bộ lịch sử làm lại. |
| 6. Thoát | Lựa chọn `6` | In `Đã lưu bản nháp. Tạm biệt!` rồi kết thúc | Lựa chọn không phải số từ 1 đến 6 báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và tiếp tục menu. |

Các hàm nghiệp vụ chỉ thao tác với đối tượng `Draft`, không đọc bàn phím hay in màn hình. Lớp `Draft` khởi tạo rỗng để có thể dùng độc lập; riêng CLI khởi tạo nội dung ban đầu bằng ba thao tác gõ, nhờ đó nội dung `Chào anh Hùng` cũng có thể được hoàn tác.

## 2. Luồng chương trình

1. Tạo `Draft` với các từ `Chào`, `anh`, `Hùng`, sau đó lặp lại menu đến khi chọn thoát.
2. Với lựa chọn 1, hiển thị `draft.text()`. Với lựa chọn 2, đọc từ, kiểm tra dữ liệu, nối từ vào cuối, ghi `("gõ", từ)` vào `undo_stack` và xóa `redo_stack`.
3. Với lựa chọn 3, nếu có từ thì lấy từ cuối, ghi `("xóa", từ)` vào `undo_stack` và xóa `redo_stack`.
4. Undo lấy thao tác trên `undo_stack`: thao tác gõ thì bỏ từ cuối, thao tác xóa thì thêm lại từ; sau đó chuyển thao tác sang `redo_stack`.
5. Redo làm lại thao tác trên `redo_stack`, rồi chuyển nó về `undo_stack`.
6. Các lỗi dữ liệu, Stack rỗng và lựa chọn menu sai đều được thông báo; vòng lặp tiếp tục. Chọn 6 hoặc gặp EOF thì kết thúc an toàn.

## 3. Hai ngăn xếp sau từng thao tác của màn hình mẫu

Quy ước: phần tử bên trái là đáy, phần tử bên phải là đỉnh. Với thao tác làm lại, minh họa theo chuỗi trong kiểm tra CLI sau màn hình mẫu.

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
|---|---|---|---|
| Ban đầu | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| Xóa `Hùng` | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[]` |
| Gõ `Lan` | `Chào anh Lan` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| Hoàn tác gõ `Lan` | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| Hoàn tác xóa `Hùng` | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[("gõ", "Lan"), ("xóa", "Hùng")]` |
| Làm lại xóa `Hùng` | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| Gõ `ơi` (xóa lịch sử làm lại) | `Chào anh ơi` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng"), ("xóa", "Hùng"), ("gõ", "ơi")]` | `[]` |

## 4. Vì sao đỉnh Stack ở cuối list

List của Python hỗ trợ `append` ở cuối với thời gian khấu hao **O(1)** và `pop()` ở cuối với **O(1)**. Nếu đặt đỉnh ở đầu, thêm hoặc lấy phần tử đầu thường phải dời các phần tử còn lại, nên `insert(0, value)` và `pop(0)` tốn **O(n)**. Vì vậy đỉnh ở cuối làm `push` và `pop` hiệu quả hơn. `peek` truy cập `_items[-1]` trong **O(1)**; `size` và kiểm tra rỗng cũng **O(1)**.

## 5. Xử lý bẫy và tính nhất quán

- Từ hợp lệ sau khi bỏ khoảng trắng đầu/cuối phải có 1–20 ký tự và không chứa ký tự khoảng trắng ở giữa. Dữ liệu không hợp lệ bị từ chối trước khi thay đổi tin nhắn hay hai Stack.
- Xóa từ khi tin nhắn rỗng, undo khi `undo_stack` rỗng và redo khi `redo_stack` rỗng đều báo lỗi rõ ràng, không làm thay đổi trạng thái.
- Undo một lần xóa sẽ nối lại đúng từ đã xóa; redo thao tác đó sẽ xóa lại từ ấy. Undo thao tác gõ sẽ bỏ từ được gõ.
- Một thao tác gõ/xóa hợp lệ mới làm sạch toàn bộ `redo_stack`; do đó không thể làm lại nhánh lịch sử đã bị thay thế.
- `peek` chỉ đọc phần tử đỉnh, không lấy khỏi Stack. `pop`/`peek` trên Stack rỗng báo `IndexError("ngăn xếp rỗng")`.
- Lựa chọn menu được so sánh dưới dạng chuỗi, vì vậy dữ liệu không phải số hoặc ngoài khoảng 1–6 đều được báo sai và menu vẫn chạy.
