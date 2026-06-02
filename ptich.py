order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")
    print("--------------------------------------------------")
    
    main_choice = input("Nhập lựa chọn của bạn (1-4): ")

    if main_choice not in ["1", "2", "3", "4"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if main_choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")

    elif main_choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")
            print("---------------------------------------")
            
            sub_choice = input("Nhập lựa chọn cập nhật (1-4): ")

            if sub_choice not in ["1", "2", "3", "4"]:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                continue

            if sub_choice == "1":
                order_code = input("Nhập mã đơn hàng mới: ")
                order_status = input("Nhập trạng thái đơn hàng: ")
                
                cleaned_code = order_code.strip().upper()
                cleaned_status = order_status.strip().upper()
                
                new_item = f"{cleaned_code} - {cleaned_status}"
                order_list.append(new_item)
                print("Thêm đơn hàng mới thành công!")

            elif sub_choice == "2":
                position_input = input("Nhập vị trí đơn hàng cần sửa: ")
                
                if not position_input.isdigit():
                    print("Vị trí không hợp lệ!")
                else:
                    target_index = int(position_input) - 1
                    if target_index < 0 or target_index >= len(order_list):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                    else:
                        new_code = input("Nhập mã đơn hàng mới: ")
                        new_status = input("Nhập trạng thái mới: ")
                        
                        cleaned_code = new_code.strip().upper()
                        cleaned_status = new_status.strip().upper()
                        
                        order_list[target_index] = f"{cleaned_code} - {cleaned_status}"
                        print("Cập nhật đơn hàng thành công!")

            elif sub_choice == "3":
                position_input = input("Nhập vị trí đơn hàng cần xóa: ")
                
                if not position_input.isdigit():
                    print("Vị trí không hợp lệ!")
                else:
                    target_index = int(position_input) - 1
                    if target_index < 0 or target_index >= len(order_list):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                    else:
                        removed_item = order_list.pop(target_index)
                        print(f"Đã xóa thành công đơn hàng: {removed_item}")

            elif sub_choice == "4":
                break

    elif main_choice == "3":
        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0
        
        for item in order_list:
            parts = item.split(" - ")
            status = parts[1]
            
            if status == "PENDING":
                pending_count += 1
            elif status == "DELIVERING":
                delivering_count += 1
            elif status == "COMPLETED":
                completed_count += 1
            elif status == "CANCELLED":
                cancelled_count += 1
                
        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")

    elif main_choice == "4":
        print("Thoát chương trình")
        break