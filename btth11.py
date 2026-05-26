raw_name = ""
raw_title = ""
raw_description = ""
raw_hashtag = []  

while True:

    choice_input = input("""
    =========================================
        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK 
    1. Nhập và phân tích thông tin video
    2. Chuẩn hóa tên tài khoản
    3. Kiểm tra tính hợp lệ của hashtag
    4. Tìm kiếm và thay thế từ khóa trong mô tả
    5. Thoát chương trình
    =========================================
    Lựa chọn của bạn (1-5): """).strip()

    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, hãy nhập một số nguyên từ 1-5")
        continue

    choice = int(choice_input)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ hãy hiển thị từ 1-5")
        continue

    match choice:
        case 1:
            print("\n--- CHỨC NĂNG 1: NHẬP DỮ LIỆU VÀ XEM BÁO CÁO THỐNG KÊ ---")
            raw_name = input("Nhập tên tài khoản: ")
            if not raw_name.strip():
                print("Tên tài khoản không được rỗng")
                continue

            raw_title = input("Nhập tiêu đề của video: ")

            raw_description = input("Nhập mô tả của video: ")
         
            if not raw_description.strip():
                print("Mô tả video không được rỗng")
                continue

            raw_hashtag_input = input("Nhập vào danh sách hashtag, cách nhau bởi dấu phẩy: ")

            # Xử lý dữ liệu trực tiếp
            correct_name = raw_name.strip()
            correct_title = raw_title.strip().title()
            correct_description = raw_description.strip()
            length_description = len(correct_description)
            total_words_description = len(correct_description.split())

            raw_hashtag = []
            if raw_hashtag_input.strip():
                parts = raw_hashtag_input.split(",")
                for part in parts:
                    clean_tag = part.strip()
                    if clean_tag:  
                        raw_hashtag.append(clean_tag)

            total_hashtags = len(raw_hashtag)
            description_lower = correct_description.lower()
            description_upper = correct_description.upper()

            # Hiển thị báo cáo thống kê
            print("\n================ KẾT QUẢ THỐNG KÊ ================")
            print(f"- Tên tài khoản: {correct_name}")
            print(f"- Tiêu đề video: {correct_title}")
            print(f"- Mô tả video: {correct_description}")
            print(f"- Độ dài mô tả video: {length_description} ký tự")
            print(f"- Số lượng từ trong mô tả: {total_words_description} từ")
            print(f"- Danh sách hashtag sau chuẩn hóa: {raw_hashtag}")
            print(f"- Số lượng hashtag: {total_hashtags}")
            print(f"- Mô tả viết thường: {description_lower}")
            print(f"- Mô tả viết hoa: {description_upper}")
            print("==================================================")

        case 2:
            print("\n--- CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
            if not raw_name.strip():
                print("Lỗi: Bạn chưa nhập thông tin video (Chức năng 1).")
                continue
            normalized_name = "@" + raw_name.strip().lower()

            print(f"Tên tài khoản ban đầu: \"{raw_name}\"")
            print(f"Tên tài khoản sau khi được chuẩn hoá: \"{normalized_name}\"")

        case 3:
            print("\n--- CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ ---")
            check_tag = input("Nhập hashtag cần kiểm tra: ")

            is_valid = True
            error_reason = ""

            if not check_tag.strip():
                is_valid = False
                error_reason = "Hashtag không được rỗng"
            elif not check_tag.startswith("#"):
                is_valid = False
                error_reason = "Hashtag phải bắt đầu bằng ký tự #"
            elif " " in check_tag:
                is_valid = False
                error_reason = "Hashtag không được chứa khoảng trắng"
            elif len(check_tag) < 2:
                is_valid = False
                error_reason = "Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #"
            else:
                content_after_hash = check_tag[1:]
                # Kiểm tra từng ký tự sau dấu # xem có hợp lệ không
                for char in content_after_hash:
                    if not (char.isalnum() or char == "_"):
                        is_valid = False
                        error_reason = "Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #"
                        break

            if is_valid:
                print("Hashtag hợp lệ")
                raw_hashtag.append(check_tag)
                print(f"-> Đã cập nhật danh sách hashtag mới của video: {raw_hashtag}")
            else:
                print(f"Hashtag không hợp lệ. Lý do: {error_reason}")

        case 4:
            print("\n--- CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
            if not raw_description.strip():
                print("Lỗi: Bạn chưa nhập mô tả video (Chức năng 1).")
                continue

            search_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")

            if search_word in raw_description:
                count_appear = raw_description.count(search_word)
                raw_description = raw_description.replace(search_word, replace_word)
                
                print("-> Tìm thấy từ khóa và đã thay thế thành công!")
                print(f"- Mô tả sau khi thay thế: {raw_description}")
                print(f"- Số lần từ khóa \"{search_word}\" xuất hiện: {count_appear} lần")
            else:
                print(f"Từ khóa \"{search_word}\" không tồn tại trong mô tả video.")

        case 5:
            print("Thoát chương trình")
            break 