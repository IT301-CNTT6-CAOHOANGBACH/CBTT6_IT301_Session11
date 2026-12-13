"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()

    while True:
        show_menu()
        try:
            choice_text = input("Chọn chức năng (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nCảm ơn bạn đã đọc VnExpress!")
            return

        try:
            choice = int(choice_text)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
            continue

        if choice < 1 or choice > 6:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
            continue

        if choice == 1:
            print(f"Đang đọc: {reader.current}")
        elif choice == 2:
            try:
                code = input("Mã bài: ")
                print(f"Đang đọc: {visit(reader, code)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except (EOFError, KeyboardInterrupt):
                print("\nLỗi: Chưa nhập mã bài.")
        elif choice == 3:
            try:
                print(f"Đang đọc: {go_back(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 4:
            try:
                print(f"Đang đọc: {go_forward(reader)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == 5:
            print()
            print("===== XEM LỊCH SỬ =====")
            print("1. Danh sách Quay lại")
            print("2. Danh sách Tiến tới")
            try:
                history_choice = input("Chọn danh sách (1-2): ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nLựa chọn không hợp lệ.")
                continue

            if history_choice == "1":
                items = history(reader, "back")
            elif history_choice == "2":
                items = history(reader, "forward")
            else:
                print("Lựa chọn không hợp lệ.")
                continue

            print(", ".join(items) if items else "(trống)")
        else:
            print("Cảm ơn bạn đã đọc VnExpress!")
            return


if __name__ == "__main__":
    main()
