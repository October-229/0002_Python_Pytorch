# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "适天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁", "王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎跑", "姜老道", "天运子", "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = {"适天", "天运子", "韩立", "虎跑", "姜老道", "紫灵"}


# 1. 找出同时选修了法语和艺术的学生
Q=french_set.intersection(art_set)
print(Q)
Q1=french_set & art_set
print(Q1)

# 2. 找出同时选修了所有四门课程的学生
A={x for x in french_set.intersection(art_set)}
B={y for y in football_set.intersection(basketball_set)}
C=A.intersection(B)
print(C)

# 3. 找出选修了足球，但是没有选修篮球的学生
D=football_set.difference(basketball_set)
print(D)
D2=football_set - basketball_set
print(D2)
D3={X for X in football_set if X not in basketball_set}
print(D3)


# 4. 统计每一个学生选修的课程数量
all_set1=football_set.union(basketball_set).union(french_set).union(art_set)
all_set2=basketball_set|football_set|french_set|art_set
print(all_set1)
print(all_set2)
#*set_name直接实现解包,将其中的元素全部拆成单个数据
all_list=[*football_set,*basketball_set,*french_set,*art_set]
for s in all_set2:
    print(f"{s}选修了{all_list.count(s)}门课程")
    

