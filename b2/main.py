
from kho_sach import (
    make_books,
    money,
    format_book,
    stock_summary,
    find_book,
    add_stock,
    add_book,
    sell_book,
    top_stock,
)


def show_menu():
    print("\n===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    if len(books) == 0:
        print("Kho sách đang trống.")
        return

    for index, book in enumerate(books, 1):
        print(f"{index}. {format_book(book)}")

    count, total_qty, total_value = stock_summary(books)

    print(
        f"Tổng: {count} đầu sách, {total_qty} cuốn, "
        f"trị giá {money(total_value)}"
    )


def receive_menu(books):
    code = input("Mã sách: ").strip().upper()
    book = find_book(books, code)

    if book is not None:
        print(f"Mã đã có: {book[1]} (tồn {book[2]}).")

        qty_text = input("Số lượng nhập thêm: ")

        try:
            new_qty = add_stock(book, qty_text)
            print(f"Đã cộng thêm sách. Tồn mới: {new_qty}.")
        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        title = input("Tên sách: ")
        price_text = input("Giá bán (đồng): ")
        qty_text = input("Số lượng nhập: ")

        try:
            new_book = add_book(
                books,
                code,
                title,
                price_text,
                qty_text
            )

            print(
                f"Đã thêm sách mới {new_book[0]}. "
                f"Kho có {len(books)} đầu sách."
            )

        except ValueError as error:
            print(f"Lỗi: {error}")


def sell_menu(books):
    code = input("Mã sách: ")
    qty_text = input("Số lượng bán: ")

    try:
        book = sell_book(books, code, qty_text)
        print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")

    except ValueError as error:
        print(f"Lỗi: {error}")


def top_menu(books):
    print("Top 3 sách tồn nhiều nhất:")

    top_books = top_stock(books, 3)

    if len(top_books) == 0:
        print("Kho sách đang trống.")
        return

    for index, book in enumerate(top_books, 1):
        print(f"{index}. {format_book(book)}")


def main():
    books = make_books()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_books(books)

        elif choice == "2":
            receive_menu(books)

        elif choice == "3":
            sell_menu(books)

        elif choice == "4":
            top_menu(books)

        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
