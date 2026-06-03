inventory_stock = 100
total_revenue = 0.0

def add_stock():
    print('--- NHẬP HÀNG ---')
    while True:
        try:
            amount = int(input('Nhập số lượng sản phẩm cần thêm: '))
            if amount < 0 :
                print('Vui lòng nhập số lớn hơn 0!')
                continue
            break
        except ValueError:
            print('Vui lòng nhập số nguyên!')
    global inventory_stock
    inventory_stock += amount
    print(f'Đã nhập thành công {amount} sản phẩm')
    print(f'Tồn kho hiện tại: {inventory_stock}')

def calculate_final_price(quantity, price):
    global total_revenue
    total_price  = quantity * price
    if total_price >= 1000 :
        discount = total_price * 0.1
        vat_price = (total_price - discount)*0.08
        final_total = total_price - discount + vat_price
    return total_price,discount,vat_price,final_total 


def process_sale():
    global total_revenue , inventory_stock
    print('--- BÁN HÀNG ---')
    while True:
        try:
            quantity = int(input('Nhập số lượng mua: '))
            if quantity < 0  :
                print('Vui lòng nhập số lớn hơn 0!')
                continue
            break
        except ValueError:
            print('Vui lòng nhập số nguyên!')
    if inventory_stock < 0 or inventory_stock < quantity:
        print(f'Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}')
    else:
        while True:
            try:
                price = float(input('Nhập đơn giá($): '))
                if price < 0 :
                    print('Vui lòng nhập số lớn hơn 0 !')
                    continue
                break
            except ValueError:
                print('Vui lòng nhập só nguyên !')

        total_price,discount,vat_price,final_total = calculate_final_price(quantity,price)
        print('-> Hóa đơn chi tiết:')
        print(f'Số lượng: {quantity} | Đơn giá: ${price}')
        print(f'Tạm tính: ${total_price}')
        print(f'Giảm giá: ${discount}')
        print(f'Thuế VAT: ${vat_price}')
        print(f'Tổng thanh toán: ${final_total}')

        inventory_stock -= quantity
        total_revenue += final_total
        print('Đã bán thành công!')

def print_report():
    global inventory_stock,total_revenue
    """
        - In ra tồn kho hiện tại
        - In ra tổng doanh thu
    """
    print('--- BÁO CÁO KINH DOANH ---')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phẩm')
    print(f'Tổng doanh thu: ${total_revenue}')

def main():
    while True:
        print("""\n========== TECHSTORE MANAGEMENT SYSTEM ==========
    1. Nhập thêm hàng vào kho
    2. Bán hàng (Tính toán hóa đơn)
    3. Xem báo cáo tổng quan
    4. Thoát chương trình
    =================================================""")
        
        choice = input('Chọn chức năng (1-4): ')
        print()

        if choice not in ["1","2","3","4"] :
            print('Vui lòng nhập 1-4 !')
        elif choice == "1":
            add_stock()
        elif choice =="2":
            process_sale()
        elif choice == "3":
            print_report()
        elif choice == "4":
            print('Thoát chương trình...')
            break
        
main()