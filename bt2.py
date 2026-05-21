# branch_count = int( input( "Nhập so lượng chi nhánh: "))
# class_count = int( input( "Nhập sô lớp học của moi chi nhanh: "))

# total_students = 0

# for branch in range(1, branch_count + 1):
# print(f"\nChi nhanh {branch}")

# for classroom in range(1, class_count + 1):
# student_count = int( input(f"Nhập so học viên lop {classroom}: "))
# total_students += student_count

# print(f"Chi nhánh {branch}: {total_students} học viên")
# Lỗi: Biến total_student khai báo bên ngoài vòng lặp
# vd: Nhập số lượng chi nhánh : 2
# Nhập số lớp học của mỗi chi nhánh: 2
# Chi nhánh 1:
# Nhập số sinh viên của lớp đầu tiên : 43 thì biến total_student = 0 + 43 = 43
# Nhập số sinh viên của lớp thứ hai: 43 thì biến total_student = 43 + 43 = 86
# Chi nhánh 2: 
# Nhập số sinh viên của lớp đầu tiên: 23 thì biến total_student = 86 + 23 = 109
# Nhập số sinh viên của lớp thứ hai : 23 thì biến total_student = 109 + 23 = 132
# Cách sửa:
branch_count = int( input( "Nhập so lượng chi nhánh: "))
class_count = int( input( "Nhập sô lớp học của moi chi nhanh: "))
for branch in range(1, branch_count + 1):
    print(f"\nChi nhanh {branch}")
    total_students = 0
    for classroom in range(1, class_count + 1):
        student_count = int( input(f"Nhập so học viên lop {classroom}: "))
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")