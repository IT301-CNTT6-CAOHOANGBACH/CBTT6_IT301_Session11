"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    draft = Draft()
    for word in ["Chào", "anh", "Hùng"]:
        type_word(draft, word)

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            print("Đã lưu bản nháp. Tạm biệt!")
            return

        if choice == "1":
            print(f"Tin nhắn: {draft.text()}")
        elif choice == "2":
            try:
                word = input("Từ: ")
                type_word(draft, word)
                print(f"Tin nhắn: {draft.text()}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Không nhận được từ")
                return
        elif choice == "3":
            try:
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                action, word = undo(draft)
                print(f'Đã hoàn tác ({action} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            try:
                action, word = redo(draft)
                print(f'Đã làm lại ({action} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Đã lưu bản nháp. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
