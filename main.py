class DeliveryOrder :
    def __init__(self,order_id,receiver_name,base_fee,distance,surcharge):
        self.order_id =order_id
        self.receiver_name =receiver_name
        self.base_fee =base_fee
        self.distance=distance
        self.surcharge=surcharge
        self.total_delivery_cost =0
        self.delivery_status='Chua xd'
        self.calculate_total_cost()
        self.classify_delivery_status()
    def calculate_total_cost(self):
        self.total_delivery_cost =(self.base_fee*self.distance)+self.surcharge
    def classify_delivery_status(self):
        if self.total_delivery_cost >600000:
            self.delivery_status ='Đơn hàng Đặc biệt (Ưu tiên cao - Rủi ro cao)'
        elif self.total_delivery_cost>300000:
            self.delivery_status='Đơn hàng Đường dài(Cần giám sát)'
        elif self.total_delivery_cost>100000:
            self.delivery_status='Đơn hàng cận tỉnh'
        else:
            self.delivery_status='Đơn hàng Tiêu chuẩn(Nội thành)'

class OrderManager:
    def __init__(self):
        self.orders =[
            DeliveryOrder('CH01','XE hoi',1000,10000,100),
            DeliveryOrder('CH02','XE bay',1000,10000,100),
            DeliveryOrder('CH03','XE tang',1000,10000,100),
            DeliveryOrder('CH04','XE may',1000,10000,100)

        ]
    def show_all_order(self,orders=None):
        if not self.orders:
            print('Chưa có hàng')
            return
        print(f"{'Mã đơn':<10} | {'Tên người nhận':<20} | {'Cước nền':<20} | {'Khoảng cách':<20} | {'Phụ phí':<20} | {'Tổng chi phí':<20} | {'Trạng thái đơn':<20}")
        if orders is None:
            orders =self.orders

        for order in orders:
            print(f"{order.order_id:<10} | {order.receiver_name:<20} | {order.base_fee:<20} | {order.distance:<20} | {order.surcharge:<20} | {order.total_delivery_cost:<20} | {order.delivery_status:<20}")
    def add_order(self):
        while True:
            input_id =validate('Nhập mã đơn hàng')
            for order in self.orders:
               if input_id == order.order_id:
                   print('Mã id này trùng,nhập lại')
                   continue
            else:
                print('Chưa có id này,tiến hành thêm mới')
                break
        input_name = validate('Nhập tên')
        input_base_fee =validate('Nhập cước','int')
        input_distance =validate('Nhập khoảng cách','distance')
        input_surcharge=validate('Nhập phụ phí','int')
        new_order = DeliveryOrder(input_id,input_name,input_base_fee,input_distance,input_surcharge)
        self.orders.append(new_order)
        new_order.calculate_total_cost()
        new_order.classify_delivery_status()
        print('Đã thêm sản phẩm thành công')


    def update_order(self):
        while True:
            input_id_update =validate('Nhập mã đơn hàng cần cập nhập')
            for order in self.orders:
               if input_id_update == order.order_id:
                   print('Mã id dc tìm thấy,tiến hành cập nhâp')
                   input_base_fee_update =validate('Nhập cước','int')
                   input_distance_update =validate('Nhập khoảng cách','distance')
                   input_surcharge_update=validate('Nhập phụ phí','int')
                   order.base_fee = input_base_fee_update
                   order.distance = input_distance_update
                   order.surcharge = input_surcharge_update
                   order.calculate_total_cost()
                   order.classify_delivery_status()
                   print('Đã cập nhập thành công')
            else:
                print('Ko thấy có id này,tiến hành thêm mới')
                return

    def delete_order(self):
        while True:
            input_id_del =validate('Nhập mã đơn hàng cần xóa')
            for order in self.orders:
               if input_id_del == order.order_id:
                   choice_del =input("Bạn có chắc muốn xóa vận đơn này khỏi hệ thống không? (Y/N): ")
                   if choice_del.strip().lower() == 'y':
                       self.orders.remove(order)
                       print('Đã xóa đơn hàng này')
                       return
                   else:
                       print('Bạn hủy thoa tác này')
                       return
            else:
                print('Ko thấy có id này,tiến hành thêm mới')
                return

    def search_by_receiver(self):
        search_list = []
        input_search =input("Nhập tên cần tìm: ")
        for order in self.orders:
            if input_search.strip().lower() in order.receiver_name.strip().lower():
                search_list.append(order)
        if not search_list:
            print('Ko có sản phẩm này')
        else:
            print(f'tiến hành in danh sách cần tìm gồm{len(search_list)}')
            self.show_all_order(search_list)

def menu():
    print("""
===Menu===
1.Hiện thị danh sách vận đơn trong hệ thống
2.Nhập vận đơn mới
3.Cập nhập thông tin vận đơn
4.Xóa vận đơn khỏi hệ thống
5.Tìm kiếm vận đơn theo tên người nhận
6.Thoát
==========   
""")    


def validate(prompt:str,type:str='str'):
    while True:
        user = input(prompt)
        if not user:
            print('Ko dc để trống')
            continue
        if type == 'int':
            try:
                value =int(user)
                if value < 0:
                    print('Ko đc bé hơn 0')
                    continue
                return value
            except ValueError:
                    print('Dữ liệu ko hợp lệ')
                    continue

        if type == 'distance':
            try:
                value =int(user)
                if value < 0 or value>5000:
                    print('Khoảng cách trong khoảng từ 0-5000')
                    continue
                return value
            except ValueError:
                    print('Dữ liệu ko hợp lệ')
                    continue



        return user


def main():
    order_manager =OrderManager()
    while True:
        menu()
        choice = input('Nhập lựa chọn của bạn: ')        
        match choice:
            case '1':
                order_manager.show_all_order()
                print()
            case '2':
                order_manager.add_order()
                print()
            case '3':
                order_manager.update_order()
                print()
            case '4':
                order_manager.delete_order()
                print()
            case '5':
                order_manager.search_by_receiver()
                print()
            case '6':
                print('Thoát chương trình')
                print()
                break
            case _:
                print('Lựa chọn ko hợp lệ')
                print()

if  __name__ == "__main__":
    main()