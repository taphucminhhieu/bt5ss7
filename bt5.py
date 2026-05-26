
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 

while True : 
    print("===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    print("Nhập lựa chọn của bạn (1-4):")
    status = int(input("nhập lựa chọn của bạn (1-4): "))

    match status : 
        case 1: 
            print(raw_batch)
        case 2: 
            user_input = input("Nhập thông tin người dùng (MÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI) : ")

            # Tách từng mã sản phẩm bằng dấu ;
            part = raw_batch.split(";")

            # Xóa khoảng trắng thừa và chuyển mã về chữ hoa
            raw_batch = raw_batch.replace(" ","").upper()
            
            # Tách mỗi mã thành 4 phần: loại sản phẩm, quốc gia, năm sản xuất, serial            












# phân tích : 


