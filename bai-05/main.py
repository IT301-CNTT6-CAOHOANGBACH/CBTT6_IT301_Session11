"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("MoMo cảm ơn bạn!")
            return

        if choice == "1":
            for request_id, phone, amount in queue.requests:
                print(f"{request_id} | {phone} | {money(amount)}")
            print(f"Đang chờ: {len(queue.requests)} yêu cầu")
        elif choice == "2":
            try:
                phone = input("Số điện thoại: ")
                amount = input("Số tiền: ")
                request = submit(queue, phone, amount)
                print(f"Đã nhận {request[0]}: {money(request[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("MoMo cảm ơn bạn!")
                return
        elif choice == "3":
            try:
                count = input("Số lượng yêu cầu cần xử lý: ")
                processed = process(queue, count)
                for request_id, _phone, amount in processed:
                    print(f"Đã xử lý {request_id}: {money(amount)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("MoMo cảm ơn bạn!")
                return
        elif choice == "4":
            rows = bench_drain(SIZES)
            print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
            for n, list_ms, linked_ms, deque_ms in rows:
                print(f"{n} | {list_ms:.3f} | {linked_ms:.3f} | {deque_ms:.3f}")
            list_bytes, deque_bytes = memory_report(80000)
            print(f"80000 phần tử: list {list_bytes} byte, deque {deque_bytes} byte")
        elif choice == "5":
            print("MoMo cảm ơn bạn!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
