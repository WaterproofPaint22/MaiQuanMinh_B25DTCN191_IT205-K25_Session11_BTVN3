product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Vui lòng chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} VND | Số lượng: {product['quantity']}")
                    
        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = input("Nhập giá sản phẩm: ").strip()
            quantity = input("Nhập số lượng sản phẩm: ").strip()

            if any(product["product_id"] == product_id for product in product_list):
                print(f"Mã sản phẩm {product_id} đã tồn tại. Vui lòng nhập mã khác.")
                continue

            if not price.isdigit() or int(price) <= 0:
                print("Giá sản phẩm phải là số nguyên dương!")
                continue

            if not quantity.isdigit() or int(quantity) <= 0:
                print("Số lượng sản phẩm phải là số nguyên dương!")
                continue

            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": int(price),
                "quantity": int(quantity)
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công.")

        case "3":
            target_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            target_product = None
            for prdt in product_list:
                if prdt["product_id"] == target_id:
                    target_product = prdt
                    break
                    
            if target_product is None:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
                continue
                
            new_name = input("Nhập tên sản phẩm mới: ").strip()
            price_str = input("Nhập giá sản phẩm mới: ").strip()
            qty_str = input("Nhập số lượng tồn kho mới: ").strip()
            
            if not price_str.isdigit() or int(price_str) <= 0:
                print("Giá không hợp lệ")
                continue
            elif not qty_str.isdigit() or int(qty_str) < 0:
                print("Số lượng không hợp lệ")
                continue
                
            target_product["product_name"] = new_name
            target_product["price"] = int(price_str)
            target_product["quantity"] = int(qty_str)
            print("Cập nhật thông tin sản phẩm thành công")

        case "4":
            target_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            
            target_product = None
            for prdt in product_list:
                if prdt["product_id"] == target_id:
                    target_product = prdt
                    break
                    
            if target_product is None:
                print("Không tìm thấy mã sản phẩm cần xóa!")
                continue
            
            product_list.remove(target_product)
            print("Xóa sản phẩm thành công.")

        case "5":
            print("Thoát chương trình.")

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")