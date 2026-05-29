'''
1. string is imutable, khong sua chuoi goc ma tao ra copy da duoc cat khoang trang
va return ket qua do. 
2. du lieu duoc phan tach bang dau | 
3. chuoi bi cat sai cho, lam lech du lieu
4. phan tu dau tien chua ... | phan tu tiep chua |
lam index sai
5. do bi dinh khoang trang thua o dau hoac cuoi
'''

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()


parts = transaction.split('|')


if len(parts) == 4:
   
    student_name = parts.strip().title()
  
    course_code = parts.strip().upper()
    
    amount_str = parts.strip()
    amount = int(amount_str)
    formatted_amount = f"{amount:,}" 
    
    status = parts.strip().upper()
    
    print(f"Học viên: {student_name}")
    print(f"Khóa học: {course_code}")
    print(f"Số tiền: {formatted_amount} VND")
    print(f"Trạng thái: {status}")
else:
    print("Lỗi: Dữ liệu giao dịch không đúng định dạng!")
