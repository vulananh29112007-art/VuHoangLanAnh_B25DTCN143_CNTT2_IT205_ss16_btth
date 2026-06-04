blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory(inventory):
    new_blood_inventory = []
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
    else:
        for v in inventory:
            new_value = v.split("-")
            if "" in new_value:
                pos_index = new_value.index("")
                new_value[pos_index - 1] = new_value[pos_index - 1] + "-"
                new_value.pop(pos_index)
            new_blood_inventory.append(
                {
                    "id": new_value[0],
                    "name": new_value[1],
                    "type": new_value[2],
                    "volume": new_value[3],
                    "expiry_date": new_value[4]
                }
            )
        print(
            """
--- DANH SÁCH KHO MÁU ---
Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn
--------------------------------------------------------------"""
        )
        sum_volume = 0
        for v in new_blood_inventory:
            print(f"{v['id']} | {v['name']} | {v['type']} | {v['volume']} ml | {v['expiry_date']}")
            sum_volume += int(v["volume"])
        print(f"""--------------------------------------------------------------
            Tổng thể tích máu trong kho: {sum_volume} ml
    """)


def add_blood_bag(inventory):
    while True:
        input_id = input("Nhập mã túi máu mới: ").strip().upper()
        if input_id == "":
            print("Lỗi: Mã túi máu không được để trống!")
            continue
        for v in inventory:
            if v.startswith(input_id + "-"):
                print("Lỗi: Mã túi máu đã tồn tại trong kho!")
                break
        else:
            break
    while True:
        input_name = input("Nhập tên người hiến: ").strip().upper()
        if input_name == "":
            print("Lỗi: Tên người hiến không được để trống!")
            continue
        break
    while True:
        input_volume = input("Nhập thể tích (ml): ")
        if input_volume == "":
            print("Thể tích không được để trống")
            continue
        if not input_volume.isdigit():
            print("Thể tích phải là số nguyên dương")
            continue
        input_volume = int(input_volume)
        if input_volume <= 0:
            print("Thể tích phải lớn hơn 0")
            continue
        break
    input_type = input("Nhập nhóm máu: ").strip().upper()
    input_expiry_date = input("Nhập ngày hết hạn (dd/mm/yyyy): ").strip()
    new_blood_bag = [input_id, input_name, input_type, str(input_volume), input_expiry_date]
    inventory.append("-".join(new_blood_bag))
    print(f"Thành công: đã nhập túi máu {input_id} vào kho")

def update_expiry(inventory):
    while True:
        update_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
        if update_id == "":
            print("Lỗi: Mã túi máu không được để trống!")
            continue
        for v in inventory:
            if v.startswith(update_id + "-"):
                update_expiry_date = input("Nhập ngày hết hạn mới (dd/mm/yyyy): ")
                v_split = v.split("-")
                if "" in v_split:
                    pos_index = v_split.index("")
                    v_split[pos_index - 1] = v_split[pos_index - 1] + "-"
                    v_split.pop(pos_index)
                v_split[4] = update_expiry_date
                inventory[inventory.index(v)] = "-".join(v_split)
                print(f"Thành công: đã cập nhật ngày hết hạn cho túi máu {update_id}")
                break
        else:
            print(f"Lỗi: Không tìm thấy túi máu {update_id} trong kho!")
            break

def remove_blood_bag(inventory):
    while True:
        del_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
        if del_id == "":
            print("Lỗi: Mã túi máu không được để trống!")
            continue
        for v in inventory:
            if v.startswith(del_id + "-"):
                inventory.remove(v)
                print(f"Thành công: Đã xuất túi máu {del_id} khỏi kho!")
                break
        else:
            print(f"Lỗi: Không tìm thấy túi máu {del_id} trong kho!")
            break


def main():
    while True:
        print(
    """
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình 
======================================== 
    """
        )

        choice = input("Chọn chức năng (1-5): ")
        if not choice.isdigit():
            print("Vui lòng chọn chức năng là số 1-5: ")
            continue
        choice = int(choice)
        match choice:
            case 1:
                display_inventory(blood_inventory)
            case 2:
                add_blood_bag(blood_inventory)
            case 3:
                update_expiry(blood_inventory)
            case 4:
                remove_blood_bag(blood_inventory)
            case 5:
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn khôgn hợp lệ")

main()