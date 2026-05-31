import json
import os
import csv

danh_sach = []

if os.path.exists("data.json"):
    with open("data.json", "r", encoding="utf-8") as f:
        danh_sach = json.load(f)
elif os.path.exists("data.csv"):
    with open("data.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cau_thu = {
                "ma_ct": row["ma_ct"],
                "ten_ct": row["ten_ct"],
                "so_tran": int(row["so_tran"]),
                "ban_thang": int(row["ban_thang"]),
                "kien_tao": int(row["kien_tao"]),
                "diem_thanh_tich": int(row["ban_thang"]) * 2 + int(row["kien_tao"]),
                "danh_hieu": ""
            }
            diem = cau_thu["diem_thanh_tich"]
            if diem > 40:
                cau_thu["danh_hieu"] = "Vang"
            elif diem > 20:
                cau_thu["danh_hieu"] = "Bac"
            else:
                cau_thu["danh_hieu"] = "Dong"
            danh_sach.append(cau_thu)

if len(danh_sach) == 0:
    danh_sach = [
        {"ma_ct": "CR7", "ten_ct": "Ronaldo", "so_tran": 20, "ban_thang": 15, "kien_tao": 5, "diem_thanh_tich": 35, "danh_hieu": "Bac"},
        {"ma_ct": "M10", "ten_ct": "Messi",   "so_tran": 18, "ban_thang": 22, "kien_tao": 10, "diem_thanh_tich": 54, "danh_hieu": "Vang"},
        {"ma_ct": "NM9", "ten_ct": "Neymar",  "so_tran": 15, "ban_thang":  8, "kien_tao":  4, "diem_thanh_tich": 20, "danh_hieu": "Dong"},
    ]

while True:
    print("\n" + "=" * 50)
    print("   QUẢN LÝ CẦU THỦ BÓNG ĐÁ")
    print("=" * 50)
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xoá cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị cầu thủ có nhiều/ít danh hiệu nhất")
    print("10. Thoát")
    print("=" * 50)
    lua_chon = input("Chọn chức năng (1-10): ").strip()

    if lua_chon == "1":
        if len(danh_sach) == 0:
            print("Danh sách cầu thủ trống!")
        else:
            print("\n{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<8}".format(
                "Mã CT", "Tên CT", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm thành tích", "Danh hiệu"))
            print("-" * 80)
            for ct in danh_sach:
                print("{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<8}".format(
                    ct["ma_ct"], ct["ten_ct"], ct["so_tran"],
                    ct["ban_thang"], ct["kien_tao"],
                    ct["diem_thanh_tich"], ct["danh_hieu"]))

    elif lua_chon == "2":
        print("\n--- THÊM MỚI CẦU THỦ ---")
        ma_ct = input("Nhập mã cầu thủ: ").strip().upper()

        ma_ton_tai = False
        for ct in danh_sach:
            if ct["ma_ct"] == ma_ct:
                ma_ton_tai = True
                break

        if ma_ton_tai:
            print("Mã cầu thủ đã tồn tại! Vui lòng nhập mã khác.")
        else:
            ten_ct = input("Nhập tên cầu thủ: ").strip()

            so_tran_hop_le = False
            so_tran = 0
            while not so_tran_hop_le:
                try:
                    so_tran = int(input("Nhập số trận: "))
                    if so_tran >= 0:
                        so_tran_hop_le = True
                    else:
                        print("Số trận phải >= 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            ban_thang_hop_le = False
            ban_thang = 0
            while not ban_thang_hop_le:
                try:
                    ban_thang = int(input("Nhập số bàn thắng: "))
                    if ban_thang >= 0:
                        ban_thang_hop_le = True
                    else:
                        print("Số bàn thắng phải >= 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            kien_tao_hop_le = False
            kien_tao = 0
            while not kien_tao_hop_le:
                try:
                    kien_tao = int(input("Nhập số kiến tạo: "))
                    if kien_tao >= 0:
                        kien_tao_hop_le = True
                    else:
                        print("Số kiến tạo phải >= 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            diem_thanh_tich = (ban_thang * 2) + kien_tao
            if diem_thanh_tich > 40:
                danh_hieu = "Vang"
            elif diem_thanh_tich > 20:
                danh_hieu = "Bac"
            else:
                danh_hieu = "Dong"

            cau_thu_moi = {
                "ma_ct": ma_ct,
                "ten_ct": ten_ct,
                "so_tran": so_tran,
                "ban_thang": ban_thang,
                "kien_tao": kien_tao,
                "diem_thanh_tich": diem_thanh_tich,
                "danh_hieu": danh_hieu
            }
            danh_sach.append(cau_thu_moi)
            print(f"Thêm cầu thủ thành công! Điểm thành tích: {diem_thanh_tich} | Danh hiệu: {danh_hieu}")

    elif lua_chon == "3":
        print("\n--- CẬP NHẬT THÔNG TIN CẦU THỦ ---")
        ma_ct = input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()

        vi_tri = -1
        for i in range(len(danh_sach)):
            if danh_sach[i]["ma_ct"] == ma_ct:
                vi_tri = i
                break

        if vi_tri == -1:
            print("Không tìm thấy cầu thủ với mã:", ma_ct)
        else:
            ct = danh_sach[vi_tri]
            print(f"Thông tin hiện tại: {ct['ten_ct']} | Bàn thắng: {ct['ban_thang']} | Kiến tạo: {ct['kien_tao']}")

            ban_thang_hop_le = False
            ban_thang_moi = 0
            while not ban_thang_hop_le:
                try:
                    ban_thang_moi = int(input("Nhập số bàn thắng mới: "))
                    if ban_thang_moi >= 0:
                        ban_thang_hop_le = True
                    else:
                        print("Số bàn thắng phải >= 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            kien_tao_hop_le = False
            kien_tao_moi = 0
            while not kien_tao_hop_le:
                try:
                    kien_tao_moi = int(input("Nhập số kiến tạo mới: "))
                    if kien_tao_moi >= 0:
                        kien_tao_hop_le = True
                    else:
                        print("Số kiến tạo phải >= 0!")
                except ValueError:
                    print("Vui lòng nhập số nguyên!")

            diem_moi = (ban_thang_moi * 2) + kien_tao_moi
            if diem_moi > 40:
                danh_hieu_moi = "Vang"
            elif diem_moi > 20:
                danh_hieu_moi = "Bac"
            else:
                danh_hieu_moi = "Dong"

            danh_sach[vi_tri]["ban_thang"] = ban_thang_moi
            danh_sach[vi_tri]["kien_tao"] = kien_tao_moi
            danh_sach[vi_tri]["diem_thanh_tich"] = diem_moi
            danh_sach[vi_tri]["danh_hieu"] = danh_hieu_moi

            print(f"Cập nhật thành công! Điểm thành tích mới: {diem_moi} | Danh hiệu: {danh_hieu_moi}")

    elif lua_chon == "4":
        print("\n--- XOÁ CẦU THỦ ---")
        ma_ct = input("Nhập mã cầu thủ cần xoá: ").strip().upper()

        vi_tri = -1
        for i in range(len(danh_sach)):
            if danh_sach[i]["ma_ct"] == ma_ct:
                vi_tri = i
                break

        if vi_tri == -1:
            print("Không tìm thấy cầu thủ với mã:", ma_ct)
        else:
            xac_nhan = input(f"Bạn có chắc muốn xoá '{danh_sach[vi_tri]['ten_ct']}'? (co/khong): ").strip().lower()
            if xac_nhan == "co":
                danh_sach.pop(vi_tri)
                print("Đã xoá cầu thủ thành công!")
            else:
                print("Huỷ thao tác xoá.")

    elif lua_chon == "5":
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        print("1. Tìm theo Tên")
        print("2. Tìm theo Mã CT")
        kieu_tim = input("Chọn kiểu tìm kiếm: ").strip()

        ket_qua = []
        if kieu_tim == "1":
            tu_khoa = input("Nhập tên cầu thủ (gần đúng): ").strip().lower()
            for ct in danh_sach:
                if tu_khoa in ct["ten_ct"].lower():
                    ket_qua.append(ct)
        elif kieu_tim == "2":
            ma_tim = input("Nhập mã cầu thủ: ").strip().upper()
            for ct in danh_sach:
                if ct["ma_ct"] == ma_tim:
                    ket_qua.append(ct)
        else:
            print("Lựa chọn không hợp lệ!")

        if len(ket_qua) == 0:
            print("Không tìm thấy cầu thủ phù hợp!")
        else:
            print(f"\nTìm thấy {len(ket_qua)} cầu thủ:")
            print("{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<8}".format(
                "Mã CT", "Tên CT", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm thành tích", "Danh hiệu"))
            print("-" * 80)
            for ct in ket_qua:
                print("{:<8} {:<15} {:<8} {:<10} {:<10} {:<15} {:<8}".format(
                    ct["ma_ct"], ct["ten_ct"], ct["so_tran"],
                    ct["ban_thang"], ct["kien_tao"],
                    ct["diem_thanh_tich"], ct["danh_hieu"]))

    elif lua_chon == "6":
        print("\n--- SẮP XẾP DANH SÁCH CẦU THỦ ---")
        print("1. Theo Điểm thành tích giảm dần")
        print("2. Theo Bàn thắng giảm dần")
        kieu_sx = input("Chọn kiểu sắp xếp: ").strip()

        if kieu_sx == "1":
            n = len(danh_sach)
            for i in range(n - 1):
                for j in range(n - 1 - i):
                    if danh_sach[j]["diem_thanh_tich"] < danh_sach[j + 1]["diem_thanh_tich"]:
                        danh_sach[j], danh_sach[j + 1] = danh_sach[j + 1], danh_sach[j]
            print("Đã sắp xếp theo Điểm thành tích giảm dần!")
        elif kieu_sx == "2":
            n = len(danh_sach)
            for i in range(n - 1):
                for j in range(n - 1 - i):
                    if danh_sach[j]["ban_thang"] < danh_sach[j + 1]["ban_thang"]:
                        danh_sach[j], danh_sach[j + 1] = danh_sach[j + 1], danh_sach[j]
            print("Đã sắp xếp theo Bàn thắng giảm dần!")
        else:
            print("Lựa chọn không hợp lệ!")

        print("\n{:<8} {:<15} {:<10} {:<15} {:<8}".format(
            "Mã CT", "Tên CT", "Bàn thắng", "Điểm thành tích", "Danh hiệu"))
        print("-" * 65)
        for ct in danh_sach:
            print("{:<8} {:<15} {:<10} {:<15} {:<8}".format(
                ct["ma_ct"], ct["ten_ct"], ct["ban_thang"],
                ct["diem_thanh_tich"], ct["danh_hieu"]))

    elif lua_chon == "7":
        print("\n--- THỐNG KÊ CẦU THỦ THEO DANH HIỆU ---")
        print("1. Danh hiệu Vàng")
        print("2. Danh hiệu Bạc")
        print("3. Danh hiệu Đồng")
        chon_dh = input("Chọn danh hiệu: ").strip()

        if chon_dh == "1":
            danh_hieu_tim = "Vang"
            ten_danh_hieu = "Vàng"
        elif chon_dh == "2":
            danh_hieu_tim = "Bac"
            ten_danh_hieu = "Bạc"
        elif chon_dh == "3":
            danh_hieu_tim = "Dong"
            ten_danh_hieu = "Đồng"
        else:
            danh_hieu_tim = ""
            ten_danh_hieu = ""
            print("Lựa chọn không hợp lệ!")

        if danh_hieu_tim != "":
            dem = 0
            print(f"\nDanh sách cầu thủ đạt danh hiệu {ten_danh_hieu}:")
            print("{:<8} {:<15} {:<15}".format("Mã CT", "Tên CT", "Điểm thành tích"))
            print("-" * 45)
            for ct in danh_sach:
                if ct["danh_hieu"] == danh_hieu_tim:
                    print("{:<8} {:<15} {:<15}".format(
                        ct["ma_ct"], ct["ten_ct"], ct["diem_thanh_tich"]))
                    dem += 1
            print(f"\nTổng số: {dem} cầu thủ")

    elif lua_chon == "8":
        print("\n--- THỐNG KÊ SỐ LƯỢNG CẦU THỦ THEO DANH HIỆU ---")
        so_vang = 0
        so_bac = 0
        so_dong = 0

        for ct in danh_sach:
            if ct["danh_hieu"] == "Vang":
                so_vang += 1
            elif ct["danh_hieu"] == "Bac":
                so_bac += 1
            elif ct["danh_hieu"] == "Dong":
                so_dong += 1

        print(f"{'Danh hiệu':<15} {'Số lượng':<10}")
        print("-" * 30)
        print(f"{'Vàng':<15} {so_vang:<10}")
        print(f"{'Bạc':<15} {so_bac:<10}")
        print(f"{'Đồng':<15} {so_dong:<10}")
        print(f"{'Tổng cộng':<15} {so_vang + so_bac + so_dong:<10}")

    elif lua_chon == "9":
        print("\n--- CẦU THỦ CÓ NHIỀU/ÍT DANH HIỆU NHẤT ---")
        if len(danh_sach) == 0:
            print("Danh sách trống!")
        else:
            diem_max = danh_sach[0]["diem_thanh_tich"]
            diem_min = danh_sach[0]["diem_thanh_tich"]

            for ct in danh_sach:
                if ct["diem_thanh_tich"] > diem_max:
                    diem_max = ct["diem_thanh_tich"]
                if ct["diem_thanh_tich"] < diem_min:
                    diem_min = ct["diem_thanh_tich"]

            print(f"\n>>> Cầu thủ có nhiều danh hiệu nhất (Điểm: {diem_max}):")
            print("{:<8} {:<15} {:<15} {:<8}".format("Mã CT", "Tên CT", "Điểm thành tích", "Danh hiệu"))
            print("-" * 55)
            for ct in danh_sach:
                if ct["diem_thanh_tich"] == diem_max:
                    print("{:<8} {:<15} {:<15} {:<8}".format(
                        ct["ma_ct"], ct["ten_ct"], ct["diem_thanh_tich"], ct["danh_hieu"]))

            print(f"\n>>> Cầu thủ có ít danh hiệu nhất (Điểm: {diem_min}):")
            print("{:<8} {:<15} {:<15} {:<8}".format("Mã CT", "Tên CT", "Điểm thành tích", "Danh hiệu"))
            print("-" * 55)
            for ct in danh_sach:
                if ct["diem_thanh_tich"] == diem_min:
                    print("{:<8} {:<15} {:<15} {:<8}".format(
                        ct["ma_ct"], ct["ten_ct"], ct["diem_thanh_tich"], ct["danh_hieu"]))

    elif lua_chon == "10":
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(danh_sach, f, ensure_ascii=False, indent=2)
        print("Đã lưu dữ liệu. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 10.")