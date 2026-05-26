# Khởi tạo các biến lưu trữ dữ liệu toàn cục giống bài trước
raw_shop_name = ""
raw_product_name = ""
raw_description = ""
raw_category = ""
keywords_list = []
coupon_list = []  

while True:
    choice_input = input("""
    ============================================================
        HỆ THỐNG QUẢN LÝ VÀ CHUẨN HÓA THÔNG TIN SẢN PHẨM E-COMMERCE
    1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê
    2. Chuẩn hóa tên Shop
    3. Kiểm tra mã giảm giá hợp lệ
    4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
    5. Thoát chương trình
    ============================================================
    Lựa chọn của bạn (1-5): """).strip()

    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, hãy nhập một số nguyên từ 1-5")
        continue

    choice = int(choice_input)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5")
        continue

    match choice:
        case 1:
            print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU SẢN PHẨM VÀ XEM BÁO CÁO THỐNG KÊ ---")
            raw_shop_name = input("Nhập tên shop: ")
            if not raw_shop_name.strip():
                print("Tên shop không được bỏ trống")
                continue

            raw_product_name = input("Nhập tên sản phẩm: ")
            
            raw_description = input("Nhập mô tả sản phẩm: ")
            if not raw_description.strip():
                print("Mô tả sản phẩm không được rỗng")
                continue

            raw_category = input("Nhập danh mục sản phẩm: ")
            raw_keywords_input = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

            # --- XỬ LÝ DỮ LIỆU TRỰC TIẾP ---
            correct_shop_name = raw_shop_name.strip()
            correct_product_name = raw_product_name.strip().title()
            correct_description = raw_description.strip()
            length_description = len(correct_description)
            
            correct_category = raw_category.strip().lower()

            keywords_list = []
            if raw_keywords_input.strip():
                parts = raw_keywords_input.split(",")
                for part in parts:
                    clean_keyword = part.strip()
                    if clean_keyword:  
                        keywords_list.append(clean_keyword)

            total_keywords = len(keywords_list)
            description_lower = correct_description.lower()
            description_upper = correct_description.upper()

            # --- HIỂN THỊ BÁO CÁO THỐNG KÊ ---
            print("\n================ BÁO CÁO THỐNG KÊ SẢN PHẨM ================")
            print(f"- Tên shop sau xử lý: {correct_shop_name}")
            print(f"- Tên sản phẩm (Title Case): {correct_product_name}")
            print(f"- Mô tả sản phẩm: {correct_description}")
            print(f"- Độ dài mô tả sản phẩm: {length_description} ký tự")
            print(f"- Danh mục sản phẩm (chữ thường): {correct_category}")
            print(f"- Danh sách từ khóa sau chuẩn hóa: {keywords_list}")
            print(f"- Số lượng từ khóa tìm kiếm: {total_keywords}")
            print(f"- Mô tả sản phẩm dạng CHỮ THƯỜNG: {description_lower}")
            print(f"- Mô tả sản phẩm dạng CHỮ HOA: {description_upper}")
            print("===========================================================")

        case 2:
            print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN SHOP ---")
            if not raw_shop_name.strip():
                print("Lỗi: Bạn chưa nhập thông tin sản phẩm (Vui lòng thực hiện Chức năng 1 trước).")
                continue

            step1 = raw_shop_name.strip().lower()
            
            words = step1.split()
            normalized_name = "-".join(words)

            if not normalized_name.startswith("shop-"):
                normalized_name = "shop-" + normalized_name

            print(f"Tên shop ban đầu: \"{raw_shop_name}\"")
            print(f"Tên shop sau khi được chuẩn hóa: \"{normalized_name}\"")

        case 3:
            print("\n--- CHỨC NĂNG 3: KIỂM TRA MÃ GIẢM GIÁ HỢP LỆ ---")
            check_coupon = input("Nhập mã giảm giá cần kiểm tra: ")

            is_valid = True
            error_reason = ""

            if not check_coupon.strip():
                is_valid = False
                error_reason = "Mã giảm giá không được rỗng"
            elif " " in check_coupon:
                is_valid = False
                error_reason = "Mã giảm giá không được chứa khoảng trắng"
            elif len(check_coupon) < 6 or len(check_coupon) > 12:
                is_valid = False
                error_reason = "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự"
            elif check_coupon != check_coupon.upper():
                is_valid = False
                error_reason = "Mã giảm giá phải được viết hoa toàn bộ"
            elif not check_coupon.startswith("SALE"):
                is_valid = False
                error_reason = "Mã giảm giá phải bắt đầu bằng chuỗi SALE"
            else:
                for char in check_coupon:
                    if not char.isalnum():
                        is_valid = False
                        error_reason = "Mã giảm giá chỉ được chứa chữ cái và chữ số"
                        break

            if is_valid:
                print("Mã giảm giá hợp lệ")
                coupon_list.append(check_coupon)
                print(f"-> Danh sách mã giảm giá hiện tại: {coupon_list}")
            else:
                print(f"Mã giảm giá không hợp lệ. Lý do: {error_reason}")

        case 4:
            print("\n--- CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ ---")
            if not raw_description.strip():
                print("Lỗi: Bạn chưa nhập mô tả sản phẩm (Vui lòng thực hiện Chức năng 1 trước).")
                continue

            search_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")

            # Kiểm tra xem từ khóa cần tìm có tồn tại trong mô tả không
            if search_word in raw_description:
                count_appear = raw_description.count(search_word)
                raw_description = raw_description.replace(search_word, replace_word)

                print(f"Số lần xuất hiện của từ khóa: {count_appear}")
                print(f"Mô tả sau khi thay thế:\n{raw_description}")
            else:
                print(f"Không tìm thấy từ khóa \"{search_word}\" trong mô tả sản phẩm.")

        case 5:
            print("Thoát chương trình")
            break 