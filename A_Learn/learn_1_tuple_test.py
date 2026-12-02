students=(
("S001","张三",85,72,78),
("S002","李四",76,92,63),
("S003","王五",49,52,73),
("S004","赵六",90,67,79),
("S005","十一",74,85,54),
("S006","畜牧",92,46,25),
("S007","三个",73,96,85),
("S008","目前",39,25,57),
("S009","平时",56,65,73),
("S010","整个",93,64,78)
)
#计算每个学生的总分\各科的平均分,然后一并输出出来
for s in students:
    total=s[2]+s[3]+s[4]
    avg=total/3.0
    num,name,*b=s
    print(f"{name}的总成绩为{total},平均分为{avg:.1f}")



chinese_scores  =[ s[2]    for   s   in students]
math_scores     =  [s[3]    for   s   in  students]
english_scores =   [s[4]    for   s  in students]
print(f"语文最低分{min(chinese_scores)}")
print(f"语文最高分{max(chinese_scores)}")
print(f"语文平均分{sum(chinese_scores)/len(chinese_scores)}")
print(f"数学最低分{min(math_scores)}")
print(f"数学最高分{max(math_scores)}")
print(f"数学平均分{avg(math_scores)}")
print(f"英语最低分{min(english_scores)}")
print(f"英语最高分{max(english_scores)}")
print(f"英语平均分{avg(english_scores)}")





