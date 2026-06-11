# ==========================================
# DỮ LIỆU BAN ĐẦU
# ==========================================
roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

# ==========================================
# CÁC HÀM PHỤ TRỢ (HELPERS)
# ==========================================
def ghi_log(muc_do, thong_diep):
    """Giả lập việc ghi log thay cho import logging"""
    print(f"   [LOG - {muc_do}]: {thong_diep}")

def tim_tuyen_thu(danh_sach, ma_id):
    """Tìm tuyển thủ theo ID"""
    for nguoi in danh_sach:
        if nguoi["player_id"] == ma_id:
            return nguoi
    return None

def tinh_luong_thuc(nguoi):
    """Tính lương dựa trên trạng thái bằng match...case"""
    luong_goc = nguoi['salary']
    trang_thai = nguoi.get('status', 'Unknown')
    
    match trang_thai:
        case "Benched":
            return luong_goc * 0.5
        case _:
            return luong_goc

# ==========================================
# CÁC CHỨC NĂNG CHÍNH
# ==========================================
def xem_doi_hinh(danh_sach):
    if not danh_sach:
        print("\nĐội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    for nguoi in danh_sach:
        trang_thai = nguoi.get("status", "Unknown")
        ten = nguoi['name']
        
        if trang_thai == "Benched":
            ten += " [DỰ BỊ]"
            
        print(f"ID: {nguoi['player_id']:<5} | Tên: {ten:<15} | Vị trí: {nguoi['role']:<10} | Lương: {nguoi['salary']:<7} | Trạng thái: {trang_thai}")
    
    ghi_log("INFO", "HLV vừa xem đội hình.")

def chieu_mo(danh_sach):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    ma_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if tim_tuyen_thu(danh_sach, ma_id):
        print(f"Lỗi: Mã {ma_id} đã tồn tại.")
        ghi_log("WARNING", f"Chiêu mộ xịt do trùng mã {ma_id}")
        return

    ten = input("Nhập tên: ").strip()
    vi_tri = input("Nhập vị trí: ").strip()

    while True:
        try:
            luong = float(input("Nhập mức lương: "))
            if luong <= 0:
                print("Lương phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Lỗi: Lương phải là số!")

    nguoi_moi = {"player_id": ma_id, "name": ten, "role": vi_tri, "salary": luong, "status": "Active"}
    danh_sach.append(nguoi_moi)
    print(f"Thành công: Đã chiêu mộ {ten}.")
    ghi_log("INFO", f"Chiêu mộ {ten} - Lương: {luong}")

def cap_nhat_thong_tin(danh_sach):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI ---")
    ma_id = input("Nhập mã tuyển thủ cần sửa: ").strip().upper()
    
    nguoi = tim_tuyen_thu(danh_sach, ma_id)
    if not nguoi:
        print("Lỗi: Không tìm thấy tuyển thủ này.")
        return

    print(f"Đang chọn: {nguoi['name']} | Lương: {nguoi['salary']} | Trạng thái: {nguoi['status']}")
    print("1. Đổi lương\n2. Đổi trạng thái thi đấu")
    chon = input("Chọn (1-2): ").strip()

    # Match...case cho menu phụ
    match chon:
        case "1":
            try:
                luong_moi = float(input("Nhập lương mới: "))
                if luong_moi > 0:
                    nguoi['salary'] = luong_moi
                    print("Cập nhật lương thành công!")
                    ghi_log("INFO", f"Đổi lương {ma_id} thành {luong_moi}")
                else:
                    print("Lương phải lớn hơn 0!")
            except ValueError:
                print("Lỗi: Phải nhập số!")
                
        case "2":
            print("1. Active\n2. Benched")
            trang_thai_moi = input("Chọn (1-2): ").strip()
            match trang_thai_moi:
                case "1":
                    nguoi['status'] = "Active"
                    print("Đã đổi sang Active.")
                case "2":
                    nguoi['status'] = "Benched"
                    print("Đã đổi sang Benched.")
                case _:
                    print("Nhập sai lựa chọn!")
        case _:
            print("Nhập sai!")

def bao_cao_luong(danh_sach):
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    tong_tien = 0
    
    for nguoi in danh_sach:
        try:
            thuc_nhan = tinh_luong_thuc(nguoi)
            tong_tien += thuc_nhan
            print(f"Tên: {nguoi['name']:<10} | Trạng thái: {nguoi.get('status'):<8} | Thực nhận: {thuc_nhan}")
        except KeyError:
            print("Lỗi: Có dữ liệu bị hỏng!")
            return

    print("-" * 30)
    print(f"TỔNG QUỸ LƯƠNG CẦN TRẢ: {tong_tien}")
    ghi_log("INFO", "Đã in báo cáo quỹ lương.")

# ==========================================
# TỰ VIẾT TEST CƠ BẢN (Thay cho unittest)
# ==========================================
def tu_test_code():
    print("\n--- CHẠY TEST TỰ ĐỘNG ---")
    
    # Test 1: Active
    test_1 = {"salary": 5000, "status": "Active"}
    if tinh_luong_thuc(test_1) == 5000:
        print("Test 1 (Active nhận 100%): PASS")
    else:
        print("Test 1: FAIL")
        
    # Test 2: Benched
    test_2 = {"salary": 6000, "status": "Benched"}
    if tinh_luong_thuc(test_2) == 3000:
        print("Test 2 (Benched nhận 50%): PASS")
    else:
        print("Test 2: FAIL")

# ==========================================
# MAIN LOOP
# ==========================================
def main():
    while True:
        print("\n===== MENU RIKKEI ESPORTS =====")
        print("1. Xem đội hình")
        print("2. Chiêu mộ tuyển thủ")
        print("3. Cập nhật lương/trạng thái")
        print("4. Báo cáo quỹ lương")
        print("5. Chạy Test Code ẩn")
        print("6. Thoát")
        
        lua_chon = input("Chọn chức năng (1-6): ").strip()
        
        # Match...case cho menu chính
        match lua_chon:
            case "1":
                xem_doi_hinh(roster)
            case "2":
                chieu_mo(roster)
            case "3":
                cap_nhat_thong_tin(roster)
            case "4":
                bao_cao_luong(roster)
            case "5":
                tu_test_code()
            case "6":
                print("Tắt hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

# Kích hoạt chương trình
if __name__ == "__main__":
    main()