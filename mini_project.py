parking_lot = []
next_id = 1
choice = ""

while choice != "5":
    print("="*45)
    print(f"{"QUẢN LÝ BÃI BÃI XE - SMART PARKING":>40}")
    print("="*45)
    print("1. Check-in (Đăng ký xe vào)")
    print("2. Báo cáo tồn kho (Hiển thị danh sách)")
    print("3. Tìm kiếm xe (Theo biến số)")
    print("4. Check-out (Xử lý xe ra & tính phí)")
    print("5. Thoát chương trình")
    print("="*45)
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    match choice:
        # CHỨC NĂNG 1: ĐĂNG KÍ XÊ VÀO
        case "1":
            # Nhập biển số xe
            while True:
                plate = input("\nNhập biến số xe: ").strip().upper()
                if not plate:
                    print("Biển số xe không được để trống!")
                else:
                    break
            
            is_duplicate = False
            for car in parking_lot:
                if plate == car["late"]:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print(f"Xe có biển số {plate} hiện đã có trong bãi!")
                continue
                
            # Nhập loại xe
            vehicle_type = ""
            while True:
                type_input = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
                if not type_input:
                    print("Loại xe không được để trống!")
                elif type_input == "1":
                    vehicle_type == "Xe máy"
                    break
                elif type_input == "2":
                    vehicle_type == "Ô tô"
                    break
                else:
                    print("Lựa chọn sai! Loại xe phải là 1 hoặc 2. Vui lòng nhập lại.")
            
            # Nhập giờ vào
            while True:
                entry_input = input("Nhập giờ vào bãi (0-24): ").strip()
                if not entry_input:
                    print("Giờ vào không được để trống!")
                    continue
                if entry_input.isdigit():
                    entry_time = int(entry_input)
                    if 0 <= entry_time <= 24:
                        break
                    else:
                        print("Giờ vào phải nằm trong khoảng từ 0 đến 24 giờ!")
                else:
                    print("Giờ vào phải là số nguyên dương!")
            
            new_vehicle = {
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }

            parking_lot.append(new_vehicle)
            print("Thêm xe thành công!")
            next_id += 1

        # CHỨC NĂNG 2: BÁO CÁO TỒN KHO
        case "2":
            if not parking_lot:
                print("\nDanh sách bãi xe trống!")
            else:
                print()
                print(f"{'ID':<5} | {'Biển số xe':<15} | {'Loại xe':<10} | {'Giờ vào':<10}")
                print("-" * 50)
                for car in parking_lot:
                    print(f"{car['id']:<5} | {car['plate']:<15} | {car['type']:<10} | {car['entry_time']:<10}")
                print("-" * 50)

        # CHỨC NĂNG 3: TÌM KIẾM XE
        case "3":
            search_plate = input("\nNhập biển số xe cần tìm: ").strip().upper()
            if not search_plate:
                print("Biển số tìm kiếm không được để trống!")
                continue

            found_car = None
            for car in parking_lot:
                if car["plate"] == search_plate:
                    found_car = car
                    break

            if found_car:
                print("Đã tìm thấy thông tin chi tiết của xe:")
                print(found_car) 
            else:
                print(f"Không tìm thấy xe có biển số {search_plate} trong bãi!")
        
        # CHỨC NĂNG 4: CHECK OUT
        case "4":
            checkout_plate = input("\nNhập biển số xe muốn ra bãi: ").strip().upper()
            if not checkout_plate:
                print("Biển số xe không được để trống!")
                continue

        
            target_car = None
            for car in parking_lot:
                if car["plate"] == checkout_plate:
                    target_car = car
                    break

            if not target_car:
                print(f"Không tìm thấy xe có biển số {checkout_plate} trong bãi!")
                continue

        
            while True:
                exit_input = input(f"Nhập giờ ra bãi (Giờ vào của xe là {target_car['entry_time']}): ").strip()
                if not exit_input:
                    print("Giờ ra không được để trống!")
                    continue
                if not exit_input.isdigit():
                    print("Giờ ra phải là một số nguyên dương!")
                    continue

                exit_time = int(exit_input)
                if not (0 <= exit_time <= 24):
                    print("Giờ ra phải nằm trong khoảng từ 0 đến 24!")
                    continue

            
                if exit_time < target_car["entry_time"]:
                    print("Lỗi logic: Giờ ra phải lớn hơn hoặc bằng giờ vào! Vui lòng nhập lại ngay lập tức.")
                else:
                    break

        
            duration = exit_time - target_car["entry_time"]
            if target_car["type"] == "Xe máy":
                fee = duration * 5000   # 5k/giờ đối với xe máy
            else:
                fee = duration * 20000  # 20k/giờ đối với ô tô

            print("-" * 40)
            print(f"Thông tin hóa đơn xe {checkout_plate}:")
            print(f"Tổng thời gian gửi: {duration} giờ")
            print(f"Tổng chi phí bãi đỗ: {fee:,} VND")
            print("-" * 40)

        # Xóa xe khỏi danh sách (CRUD - Delete)
            parking_lot.remove(target_car)
            print("Thành công: Check-out hoàn tất, xe đã rời khỏi bãi!")
    
        case "5":
            print("")
        case _:
            print("\nERR-05: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")