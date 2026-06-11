data = [
    {
        "id": "BK001",
        "room": "Phòng A",
        "dept": "Marketing",
        "start": 9,
        "end": 12,
        "duration": 3,
        "cat": "Tiêu chuẩn",
    }
]


def get_booking_category(duration):
    if duration < 2:
        return "Ngắn"
    elif duration < 4:
        return "Tiêu chuẩn"
    elif duration < 6:
        return "Dài"
    else:
        return "Quá tải (Cần xem xét lại)"


def classify_all(bookings):
    for b in bookings:
        b["duration"] = b["end"] - b["start"]
        b["cat"] = get_booking_category(b["duration"])


def input_text(prompt, min_len=2):
    while True:
        text = input(prompt).strip()

        if not text:
            print("Lỗi: Không được để trống!")
            continue

        if len(text) < min_len:
            print(f"Lỗi: Phải có ít nhất {min_len} ký tự!")
            continue

        return text


def input_int(prompt, min_val=0, max_val=24):
    while True:
        try:
            value = int(input(prompt))

            if min_val <= value <= max_val:
                return value

            print(f"Lỗi: Giá trị phải từ {min_val} đến {max_val}")

        except ValueError:
            print("Lỗi: Phải nhập số nguyên!")


def is_conflict(bookings, room, start, end, ignore_id=None):
    for b in bookings:

        if ignore_id and b["id"].lower() == ignore_id.lower():
            continue

        if b["room"].lower() == room.lower():

            if start < b["end"] and end > b["start"]:
                return True

    return False


def show_all_bookings(bookings):

    if not bookings:
        print("\nDanh sách trống.")
        return

    print(
        f"\n{'ID':<8} | {'Phòng':<15} | {'Ban đặt':<15} | {'BĐ':<4} | {'KT':<4} | {'TG':<4} | {'Phân loại'}"
    )

    print("-" * 95)

    for b in bookings:
        print(
            f"{b['id']:<8} | "
            f"{b['room']:<15} | "
            f"{b['dept']:<15} | "
            f"{b['start']:<4} | "
            f"{b['end']:<4} | "
            f"{b['duration']:<4} | "
            f"{b['cat']}"
        )


def add_new_booking(bookings):

    print("\n--- THÊM MỚI ---")

    while True:

        b_id = input("Nhập mã ID: ").strip()

        if not b_id:
            print("Lỗi: ID không được để trống!")
            continue

        if " " in b_id:
            print("Lỗi: ID không được chứa khoảng trắng!")
            continue

        if not b_id.isalnum():
            print("Lỗi: ID chỉ chứa chữ và số!")
            continue

        if any(b["id"].lower() == b_id.lower() for b in bookings):
            print("Lỗi: ID đã tồn tại!")
            continue

        break

    room = input_text("Tên phòng: ")
    dept = input_text("Ban đặt: ")

    start = input_int("Giờ bắt đầu (0-23): ", 0, 23)
    end = input_int("Giờ kết thúc (1-24): ", 1, 24)

    if end <= start:
        print("Lỗi: Giờ kết thúc phải lớn hơn giờ bắt đầu!")
        return

    duration = end - start

    if duration > 12:
        print("Lỗi: Không được đặt quá 12 giờ!")
        return

    if is_conflict(bookings, room, start, end):
        print("Lỗi: Phòng đã được đặt trong khoảng thời gian này!")
        return

    bookings.append(
        {"id": b_id, "room": room, "dept": dept, "start": start, "end": end}
    )

    classify_all(bookings)

    print("Thêm thành công!")


def update_booking(bookings):

    b_id = input("Nhập mã ID cần sửa: ").strip()

    target = next((b for b in bookings if b["id"].lower() == b_id.lower()), None)

    if not target:
        print("Không tìm thấy ID.")
        return

    old_room = target["room"]
    old_dept = target["dept"]
    old_start = target["start"]
    old_end = target["end"]

    print("Để trống nếu không muốn thay đổi.")

    room = input(f"Phòng ({target['room']}): ").strip()
    if room:
        target["room"] = room

    dept = input(f"Ban đặt ({target['dept']}): ").strip()
    if dept:
        target["dept"] = dept

    while True:

        s = input(f"Bắt đầu ({target['start']}): ").strip()

        if s == "":
            break

        try:
            s = int(s)

            if 0 <= s <= 23:
                target["start"] = s
                break

            print("Giờ phải từ 0-23")

        except ValueError:
            print("Phải nhập số nguyên")

    while True:

        e = input(f"Kết thúc ({target['end']}): ").strip()

        if e == "":
            break

        try:
            e = int(e)

            if 1 <= e <= 24:
                target["end"] = e
                break

            print("Giờ phải từ 1-24")

        except ValueError:
            print("Phải nhập số nguyên")

    if target["end"] <= target["start"]:

        target["room"] = old_room
        target["dept"] = old_dept
        target["start"] = old_start
        target["end"] = old_end

        print("Lỗi: Giờ kết thúc phải lớn hơn giờ bắt đầu!")
        return

    duration = target["end"] - target["start"]

    if duration > 12:

        target["room"] = old_room
        target["dept"] = old_dept
        target["start"] = old_start
        target["end"] = old_end

        print("Lỗi: Không được đặt quá 12 giờ!")
        return

    if is_conflict(
        bookings, target["room"], target["start"], target["end"], target["id"]
    ):

        target["room"] = old_room
        target["dept"] = old_dept
        target["start"] = old_start
        target["end"] = old_end

        print("Lỗi: Trùng lịch đặt phòng!")
        return

    classify_all(bookings)

    print("Cập nhật thành công!")


def delete_booking(bookings):

    b_id = input("Mã ID cần xóa: ").strip()

    for i, b in enumerate(bookings):

        if b["id"].lower() == b_id.lower():

            while True:

                confirm = input(f"Xác nhận xóa {b['id']}? (Y/N): ").strip().upper()

                if confirm in ("Y", "N"):
                    break

                print("Chỉ nhập Y hoặc N!")

            if confirm == "Y":
                bookings.pop(i)
                print("Đã xóa thành công!")
            else:
                print("Đã hủy thao tác.")

            return

    print("Không tìm thấy ID.")


def search_booking(bookings):

    key = input("Nhập ID hoặc tên phòng cần tìm: ").strip().lower()

    if not key:
        print("Lỗi: Không được để trống!")
        return

    result = [b for b in bookings if key in b["id"].lower() or key in b["room"].lower()]

    if not result:
        print("Không tìm thấy dữ liệu phù hợp.")
        return

    show_all_bookings(result)


def show_stats(bookings):

    stats = {"Ngắn": 0, "Tiêu chuẩn": 0, "Dài": 0, "Quá tải (Cần xem xét lại)": 0}

    for b in bookings:
        stats[b["cat"]] += 1

    print("\n--- THỐNG KÊ ---")

    for k, v in stats.items():
        print(f"{k}: {v}")


def main():

    classify_all(data)

    while True:

        print("\n--- QUẢN LÝ LỊCH ĐẶT PHÒNG ---")
        print("1. Hiển thị danh sách")
        print("2. Thêm mới")
        print("3. Cập nhật")
        print("4. Xóa")
        print("5. Tìm kiếm")
        print("6. Thống kê")
        print("7. Phân loại lại")
        print("8. Thoát")

        choice = input("Lựa chọn (1-8): ").strip()

        if not choice.isdigit():
            print("Lỗi: Vui lòng nhập số!")
            continue

        choice = int(choice)

        if choice == 1:
            show_all_bookings(data)

        elif choice == 2:
            add_new_booking(data)

        elif choice == 3:
            update_booking(data)

        elif choice == 4:
            delete_booking(data)

        elif choice == 5:
            search_booking(data)

        elif choice == 6:
            show_stats(data)

        elif choice == 7:
            classify_all(data)
            print("Đã cập nhật!")

        elif choice == 8:
            print("Chào tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
