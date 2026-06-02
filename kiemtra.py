list_xe = [
    {
        "id": 1,
        "type": "Xe máy",
        "owner": "Nguyen Van A"
    }
]

while True:
    print("""
--- QUẢN LÝ BÃI XE - SMART PARKING ---

1. Thêm xe mới vào bãi
2. Hiển thị danh sách xe trong bãi
3. Tìm kiếm xe theo mã (ID)
4. Xóa xe khỏi bãi
5. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    match choice:
        case "1":
            while True:
                loai_xe = input("Nhập loại xe(1.xe may - 2.oto) ").strip()
                if loai_xe == "":
                    print("Loại xe không được để trống!")
                else:
                    break
            while True:
                chu_xe = input("Nhập tên chủ xe: ").strip()
                if chu_xe == "":
                    print("Tên chủ xe không được để trống!")
                else:
                    break
            if len(list_xe) == 0:
                new_id = 1
            else:
                new_id = list_xe[-1]["id"] + 1

            new_xe = {
                "id": new_id,
                "type": loai_xe,
                "owner": chu_xe
            }

            list_xe.append(new_xe)
            print("Thêm xe thành công!")
        case "2":
            if len(list_xe) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                print(f"{'ID':<6} | {'Loại xe':<15} | {'Chủ xe':<20}")
                print("-" * 50)
                for xe in list_xe:
                    print(f"{xe['id']:<6} | {xe['type']:<15} | {xe['owner']:<20}")
        case "3":
            id_card = input("Nhập ID cần tìm: ").strip()
            if id_card.isdigit():
                id_card = int(id_card)
                found = False
                for xe in list_xe:
                    if xe["id"] == id_card:
                        print("Thông tin xe:")
                        print(xe)
                        found = True
                        break
                if not found:
                    print(f"Không tìm thấy xe có ID {id_card}!")
            else:
                print("ID phải là số nguyên!")

        case "4":
            id_card = input("Nhập ID cần xóa: ").strip()
            if id_card.isdigit():
                id_card = int(id_card)
                found = False
                for xe in list_xe:
                    if xe["id"] == id_card:
                        list_xe.remove(xe)
                        found = True
                        print(f"Đã xóa xe ID {id_card} thành công!")
                        break
                if not found:
                    print("Không tìm thấy xe để xóa!")
            else:
                print("ID phải là số nguyên!")
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5!")