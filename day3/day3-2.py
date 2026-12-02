# day3-2：成绩等级（elif 多分支，从上往下命中即停）
score = int(input("输入成绩:"))

if score >= 90:
    print("优")
elif score >= 80:
    print("良")
elif score >= 60:
    print("及格")
else:
    print("不及格")
