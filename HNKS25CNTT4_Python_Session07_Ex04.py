# Input: Số lượng phiếu đăng ký (int), chuỗi thông tin đăng ký (str)
# output: Thông tin sau khi chuẩn hóa thành công hoặc thông báo lỗi

# Đề xuất giải pháp
# Xử lý chuỗi
# .split("|") để tách chuỗi gốc ra 4 phần, .strip() xóa khoảng trắng thừa
# .title() để chuẩn hóa họ tên và khóa học, .upper() → chuẩn hóa mã học viên, .lower() → chuẩn hóa email
# dùng if quantity <= 0 thì in Số lượng phiếu đăng ký không hợp lệ rồi break
# dùng if len(parts) != 4 xem đủ 4 phần ko, ko thì in Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này rồi continue sang phiếu sau
# if "@" not in email thì in ko hợp lệ rồi lại continue
# if len(student_code) < 5 thì in ko hợp lệ rồi lại continue
# Tạo mã xác nhận dùng student_id + "_" + course.upper().replace(" ", "-")
# In phiếu dùng f-string

# Luồng, các bước kèm code luôn
quantity = int(input("Nhập số lượng phiếu: "))     # nhập vào số lượng phiếu
if quantity <= 0:       # ktra số lượng phiếu < 0 thì in ko hợp lệ
    print("Số lượng phiếu ko hợp lệ")
else:    # hợp lệ thì dùng for lặp theo số phiếu
    for i in range(1, quantity+1):
        print(f"\nPhiếu đăng ký {i}: ")
        raw_data = input("Nhập thông tin đăng ký: ")   # nhập thông tin

        infos = raw_data.split("|")   # tạo biến chứa danh sách các thông tin

        if len(infos) != 4:   # ktra xem có đủ 4 phần ko
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        # Tạo biến lưu trữ từng phần thông tin và chuẩn hóa
        name = infos[0].title().strip()
        course = infos[1].title().strip()
        student_id = infos[2].upper().strip()
        email = infos[3].lower().strip()

        if "@" not in email:   # ktra có @ trong email ko, ko có thì in ko hợp lệ và continue để bỏ qua phiếu này
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        
        if len(student_id) < 5:  # ktra xem độ dài mã học viên < 5 thì in ko hợp lệ và continue để bỏ qua phiếu này
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        
        confirm_code = student_id + "_" + course.upper().replace(" ", "-")  # tạo mã xác nhận bằng cách nối mã học viến với _ với khóa đã viết hoa và đổi khoảng trắng bằng -

        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")   # in phiếu theo format đề cho
        print(f"Học viên: {name}")
        print(f"Khóa học: {course}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}") 
