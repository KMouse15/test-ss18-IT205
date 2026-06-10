
inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


def get_validate_input(prompt: str, input_type : str = 'str'):
    while True: 
        user_input = input(prompt)
        if len(user_input) == 0:
            print("dữ liệu không được để trống! nhập lại!")
            continue
        if input_type == 'int':
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu không được bé hơn 0 !")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ ! Nhập lại !")
                continue
        return user_input

def show_inventory ():
    if inventory == []:
        print("Kho hàng hiện đang trống !")
    else:
        print("---- DANH SÁCH TỒN KHO ----")
        print(f"{"ID":<5} | {"Tên hàng hóa":<15} | {"Số lượng tồn kho":<10}")
        for item in inventory:
            print(f"{item["id"]:<5} | {item["name"]:<15} | {item["quantity"]:<10}")
        print("------------------------------------------------")

def add_item ():
    add_id = get_validate_input("Nhập mã hàng hóa mới (ID): ")
    add_name = get_validate_input("Nhập tên hàng hóa: ")
    add_quantity = get_validate_input("Nhập số lượng tồn kho: ","int")

    new_add = {
        "id":add_id,
        "name":add_name,
        "quantity":add_quantity
    }

    inventory.append(new_add)
    print("Thêm hàng hóa và kho thành công!")

def update_quantity(inventory):
    update_id = get_validate_input("Nhập ID hàng hóa cần cập nhật: ")

    for item in inventory:
        if item["id"] == update_id:
            new_quantity = get_validate_input("Nhập số lượng mới: ","int")
            item["quantity"] = new_quantity
            print("Cập nhật số lượng thành công!")
            return
    print(f"Không tìm thấy hàng hóa có mã {update_id}!")
    
def main():
    while True:
        print('''
=========== Quản lý kho hàng ===========
1. Xem danh sách hàng tồn kho
2. Thêm hàng hoá mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình 
========================================
''')
        choice = input('nhập lựa chọn của bạn: ')
        match choice:
            case '1':
                show_inventory()
            case '2':
                add_item()
            case '3':
                update_quantity(inventory)
            case '4':
                print("thoát chương trình !")
                break
            case _:
                print('lựa chọn không hợp lệ !')

main()