""" 
1. total_points là biến toàn cục (global) vì được khai báo bên ngoài mọi hàm và có thể được truy cập từ nhiều nơi trong chương trình

2. Python báo lỗi UnboundLocalError vì trong hàm có lệnh:
total_points = total_points + points_earned
Khi thấy phép gán (=), Python mặc định coi total_points là biến cục bộ. Nhưng biến này chưa có giá trị trước khi được sử dụng ở vế phải nên phát sinh lỗi

3. Không. Nếu chỉ đọc hoặc print(total_points) trong hàm mà không gán giá trị mới cho nó thì chương trình vẫn chạy bình thường

4. Dùng từ khóa: global total_points để báo cho Python sử dụng biến toàn cục thay vì tạo biến cục bộ
 """

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    global total_points
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return total_points

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)