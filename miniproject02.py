parking_list = [
    {
        "id": 1,
        "plate": "29A-12345",
        "type": "Xe máy",
        "entry_time": 8
    },
    {
        "id": 2,
        "plate": "30B-56789",
        "type": "Ô tô",
        "entry_time": 9
    },
    {
        "id": 3,
        "plate": "88C-11122",
        "type": "Xe máy",
        "entry_time": 10
    },
    {
        "id": 4,
        "plate": "43A-98765",
        "type": "Ô tô",
        "entry_time": 11
    },
    {
        "id": 5,
        "plate": "17B-45678",
        "type": "Xe máy",
        "entry_time": 13
    }
]

next_id = len(parking_list) + 1 


while True:
    print("""
=======================================================
            QUẢN LÝ BÃI XE - SMART PARKING             
=======================================================
        1. Check-in (Đăng ký xe vào)                   
        2. Báo cáo tôn kho (Hiển thị danh sách)
        3. Tìm kiêm xe (Theo biển sô)
        4. Check-out (Xử lý xe ra & Tính phí)
        5. Thoát chương trình
========================================================
""")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5):"))
    
    except: 
        print("Dữ liệu không hợp lệ!!!")
        continue 

    match choice : 
        case 1: 
            while True: 
                plate = input("Nhập biển số xe vd(29A-12345):").strip().upper()

                if plate =="": 
                    print("Dữ liệu rỗng vui lòng nhập lại vd(29A-12345)")
                    continue 
                duplicate = False 

                for car in parking_list: 
                    if plate == car["plate"]: 
                        duplicate = True 
                        break
                if duplicate: 
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                else: 
                    break

            while True: 
                 
                try: 
                    type = int(input("Nhập loại xe(1.Ô tô/2.Xe máy):"))
                except ValueError: 
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue
                
                match type: 
                    case 1: 
                        type = "Ô tô"
                        break
                    case 2: 
                        type = "Xe máy"
                        break
                    case _: 
                        print("Vui lòng nhập 1 hoặc 2 !!!")
            while True: 
                try:
                    entry_time = int(input("Nhập thời gian vào:"))
                    break
                except ValueError: 
                    print("Dữ liệu không hợp lệ!!")    
                    continue

            new_car = {
                "id":next_id,
                "plate":plate, 
                "type":type, 
                "entry_time":entry_time

            }
            parking_list.append(new_car)
            print("Đăng ký xe thành công !!!")
        case 2: 
            if len(parking_list) == 0: 
                print("Bãi xe hiện đang trống!!")
            else: 

                print("\nID   | Biển số xe     | Loại xe   | Giờ vào")
                print("-" * 45)
                for i in range(len(parking_list)): 
                    print(
                        f"{parking_list[i]["id"]:<10}|"
                        f"{parking_list[i]["plate"]:<15}|"
                        f"{parking_list[i]["type"]:<20}|"
                        f"{parking_list[i]["entry_time"]}"
                    )
      
        case 3: 
            while True: 
                plate = input("Nhập biển số xe vd(29A-12345):").strip().upper()

                if plate =="": 
                    print("Dữ liệu rỗng vui lòng nhập lại vd(29A-12345)")
                    continue 
                found = False 

                for car in parking_list: 
                    if plate == car["plate"]: 
                        found = True 
                        print(f"Thông tin chi tiết:{car}")
                        break 
                if not found: 
                    print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                    break
        case 4:
            while True: 
                plate = input("Nhập biển số xe vd(29A-12345):").strip().upper()

                if plate =="": 
                    print("Dữ liệu rỗng vui lòng nhập lại vd(29A-12345)")
                    continue 
                found = False 

                for index,car in enumerate(parking_list) : 
                    if plate == car["plate"]: 
                        found = True 
                        index_delete = index
                        break 
                if found == True :

                    exit_time = int(input("Nhập thời gian ra:"))
                    if(exit_time < parking_list[index_delete]["entry_time"]): 
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue 
                    else: 
                        pay = (exit_time - parking_list[index_delete]["entry_time"])*10000
                        parking_list.remove(parking_list[index_delete])
                        print(f"Tổng chi phí phải trả:{pay} VNĐ")
                        print(f"[Thành công]:Đã xóa xe id:{index_delete+1}")
                        break 

                else: 
                    print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                    break 

        case 5: 
            print("Thoát chương trình thành công!!!")
            break

        case _:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")



