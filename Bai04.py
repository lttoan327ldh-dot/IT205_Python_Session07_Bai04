# =====================================================
# [Vận dụng chuyên sâu] Hệ Thống Chuẩn Hoá Mã Đăng Ký Khoá Học
# =====================================================
#
# PHÂN TÍCH INPUT / OUTPUT
#
# Input:
# - Số lượng phiếu đăng ký (int)
# - Chuỗi đăng ký theo định dạng:
#   Họ tên | Tên khóa học | Mã học viên | Email
#
# Output:
# - Thông tin đã chuẩn hóa:
#   + Học viên
#   + Khóa học
#   + Mã học viên
#   + Email
#   + Mã xác nhận
#
# GIẢI PHÁP
#
# 1. Nhập số lượng phiếu đăng ký.
# 2. Kiểm tra số lượng > 0.
# 3. Với mỗi phiếu:
#    - Tách dữ liệu bằng dấu "|".
#    - Kiểm tra đủ 4 phần.
#    - Chuẩn hóa:
#        + Họ tên -> title()
#        + Khóa học -> title()
#        + Mã học viên -> upper()
#        + Email -> lower()
#    - Kiểm tra email chứa "@".
#    - Kiểm tra mã học viên có độ dài >= 5.
#    - Tạo mã xác nhận:
#        student_code + "_" + course_name.upper().replace(" ", "-")
#    - In kết quả.
#
# PSEUDOCODE
#
# Nhập n
# Nếu n <= 0:
#     In lỗi và kết thúc
#
# Lặp n lần:
#     Nhập chuỗi đăng ký
#     split("|")
#
#     Nếu không đủ 4 phần:
#         Báo lỗi
#         continue
#
#     Chuẩn hóa dữ liệu
#
#     Nếu email không hợp lệ:
#         Báo lỗi
#         continue
#
#     Nếu mã học viên không hợp lệ:
#         Báo lỗi
#         continue
#
#     Tạo mã xác nhận
#     In kết quả
#
# =====================================================

num_forms = int(input("Nhập số lượng phiếu đăng ký: "))

# Edge Case 1
if num_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")

else:
    for _ in range(num_forms):

        registration = input("Nhập thông tin đăng ký: ").strip()

        # Tách dữ liệu
        parts = registration.split("|")

        # Edge Case 2
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

        # Chuẩn hóa dữ liệu
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()

        # Edge Case 3
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        # Edge Case 4
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        # Tạo mã xác nhận
        confirm_code = (
            student_code +
            "_" +
            course_name.upper().replace(" ", "-")
        )

        # Hiển thị kết quả
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")
        print()