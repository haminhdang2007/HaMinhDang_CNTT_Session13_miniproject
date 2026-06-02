parking_lot = []
next_id = 1

def check_in():
    global next_id
    plate = input("Nhập biển số xe: ").strip()
    if plate == "":
        print("[ERR-01]: Biển số không được để trống!")
        return

    for vehicle in parking_lot:
        if vehicle["plate"] == plate:
            print(f"[ERR-02]: Biển số {plate} đã tồn tại trong hệ thống!")
            return

    while True:
        try:
            vtype = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
            if vtype in [1, 2]:
                break
            else:
                print("[ERR-03]: Loại xe chỉ được là 1 hoặc 2!")
        except ValueError:
            print("[ERR-03]: Vui lòng nhập số nguyên hợp lệ!")

    while True:
        try:
            entry_time = int(input("Nhập giờ vào (số nguyên): "))
            break
        except ValueError:
            print("[ERR-01]: Giờ vào phải là số nguyên!")
    
    parking_lot.append({
        "id": next_id,
        "plate": plate,
        "type": vtype,
        "entry_time": entry_time
    })
    print(f"[Thành công]: Xe {plate} đã check-in với ID {next_id}.")
    next_id += 1

def report():
    if not parking_lot:
        print("[Thông báo]: Bãi xe hiện đang trống!")
        return
    
    print("ID | Biển số xe   | Loại xe | Giờ vào")
    print("--------------------------------------")
    for v in parking_lot:
        vtype = "Xe máy" if v["type"] == 1 else "Ô tô"
        print(f"{v['id']:2} | {v['plate']:12} | {vtype:7} | {v['entry_time']}")
    print("--------------------------------------")

def search_vehicle():
    plate = input("Nhập biển số xe cần tìm: ").strip()
    for v in parking_lot:
        if v["plate"] == plate:
            print("Thông tin chi tiết:", v)
            return
    print(f"[ERR-04]: Không tìm thấy biển số {plate} trong hệ thống!")

def check_out():
    plate = input("Nhập biển số xe cần ra: ").strip()
    for v in parking_lot:
        if v["plate"] == plate:
            while True:
                try:
                    exit_time = int(input("Nhập giờ ra: "))
                    if exit_time < v["entry_time"]:
                        print("[ERR-05]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue
                    break
                except ValueError:
                    print("[ERR-01]: Giờ ra phải là số nguyên!")

            hours = exit_time - v["entry_time"]
            fee = hours * (5000 if v["type"] == 1 else 10000)
            print(f"Tổng phí phải trả: {fee} VND")
            
            parking_lot.remove(v)
            print(f"[Thành công]: Đã xóa xe ID {v['id']} thành công!")
            return
    print(f"[ERR-04]: Không tìm thấy biển số {plate} trong hệ thống!")

def main():
    while True:
        print("\n=== SMART PARKING SYSTEM ===")
        print("1. Check-in (Đăng ký xe vào)")
        print("2. Báo cáo tồn kho (Hiển thị danh sách)")
        print("3. Tìm kiếm xe (Theo biển số)")
        print("4. Check-out (Xử lý xe ra & Tính phí)")
        print("5. Thoát chương trình")
        print("=============================")
        
        try:
            choice = int(input("Nhập lựa chọn của bạn (1-5): "))
        except ValueError:
            print("[ERR-01]: Vui lòng nhập số nguyên từ 1-5!")
            continue
        
        if choice == 1:
            check_in()
        elif choice == 2:
            report()
        elif choice == 3:
            search_vehicle()
        elif choice == 4:
            check_out()
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("[ERR-01]: Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()
