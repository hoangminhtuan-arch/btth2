total_budget = 0
avg_revenue = 0
date = 0
aim = 0
for i in range(1,8):
    salary = int(input(f"Nhap doanh thu Ngay {i}: "))
    total_budget = total_budget + salary
    date += 1
    if(salary >= 500000):
        aim += 1


avg_revenue = total_budget / date

print("===== Bao cao doanh thu =====")
print(f"Tong doanh thu ca tuan: {total_budget}")
print(f"Doanh thu trung binh moi ngay la: {avg_revenue}")
print(f"So ngay dat doanh thu muc tieu: {aim} ngay")
