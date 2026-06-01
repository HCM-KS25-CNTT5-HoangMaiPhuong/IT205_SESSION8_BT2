product_description = ""
current_discount_code = ""

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
        continue

    match choice:

        case 1:
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_description = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống.")
                continue

            if product_description.strip() == "":
                print("Mô tả sản phẩm không được rỗng.")
                continue

            shop_name = shop_name.strip()
            product_name = product_name.strip().title()
            product_description = product_description.strip()
            category = " ".join(category.split()).lower()

            keyword_count = keywords.count(",") + 1

            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả sản phẩm:", product_description)
            print("Độ dài mô tả:", len(product_description))
            print("Danh mục:", category)
            print("Danh sách từ khóa:", keywords.strip())
            print("Số lượng từ khóa:", keyword_count)

            print("Mô tả chữ thường:")
            print(product_description.lower())

            print("Mô tả chữ hoa:")
            print(product_description.upper())

        case 2:
            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống.")
                continue

            original_name = shop_name

            shop_name = shop_name.strip().lower()
            shop_name = "-".join(shop_name.split())

            if not shop_name.startswith("shop-"):
                shop_name = "shop-" + shop_name

            print("Tên shop ban đầu:")
            print(original_name)

            print("Tên shop sau chuẩn hóa:")
            print(shop_name)

        case 3:
            discount_code = input("Nhập mã giảm giá: ").strip()

            if discount_code == "":
                print("Mã giảm giá không được rỗng.")
            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng.")
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự.")
            elif discount_code != discount_code.upper():
                print("Mã giảm giá phải được viết hoa toàn bộ.")
            elif not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số.")
            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE.")
            else:
                print("Mã giảm giá hợp lệ.")

                current_discount_code = discount_code

                print("Mã giảm giá hiện tại:")
                print(current_discount_code)

        case 4:
            if product_description.strip() == "":
                print("Chưa có mô tả sản phẩm.")
                continue

            keyword_find = input("Nhập từ khóa cần tìm: ").strip()
            keyword_replace = input("Nhập từ khóa thay thế: ").strip()

            count = product_description.count(keyword_find)

            if count > 0:
                product_description = product_description.replace(
                    keyword_find, keyword_replace
                )

                print("Số lần xuất hiện:", count)
                print("Mô tả sau khi thay thế:")
                print(product_description)
            else:
                print("Không tìm thấy từ khóa trong mô tả.")

        case 5:
            print("Thoát chương trình.")
            break
