"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets = make_show()
    scanned = set()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            code = input("Mã vé: ").strip()
            try:
                seat = scan(tickets, scanned, code)
                print(f"Mời vào, ghế {seat}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            code = input("Mã vé: ").strip()
            try:
                seat = refund(tickets, scanned, code)
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print("1. Số khách đã vào  2. Vé chưa vào")
            stats_choice = input("Chọn: ").strip()
            if stats_choice == "1":
                print(arrived_line(tickets, scanned))
            elif stats_choice == "2":
                remaining = not_arrived(tickets, scanned)
                if remaining:
                    print("Chưa vào: " + ", ".join(remaining))
                else:
                    print("Chưa vào: không có")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "4":
            print(f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
