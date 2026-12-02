#列表推导式--->语法格式1[(要插入的值) for i in [序列/列表]]
num_list=[i**2 for i in range(1,21)]
print(num_list)
#列表推导式--->语法格式1[(要插入的值) for i in [序列/列表] if 条件]
new_list=[i**2 for i in num_list if i%2==0]
print(new_list)
num_lisr1=[19,23,54,64,875,20,109,232,123,54]
num_list2=[55,80,72,35,60,123,54,29,91]
num1=[19,23,54,64,875,20,109,232,123,54]
num2=[*num_lisr1,*num_list2]#解包操作,用*将列表解包
num3=[]
for num in num_list2:
    num1.append(num)
print("尾插法合并后的列表:",num1)

num_list=[]
for num in num2:
    if num not in num_list:
        num_list.append(num)
print("尾插法去重后:",num_list)

#定义一个空列表
num_list=[]
i=0
#将用户输入的十个数字存入列表
for i in range(10):
    num=int(input("请输入数字:"))
    num_list.append(num)
print(f"数字列表为:{num_list}")
#排序
num_list.sort()
print(f"排序后的数字列表为:{num_list}")
#输出其中的最小值最大值和平均值
print(f"最小值为:",min(num_list))
print(f"最大值为:",max(num_list))
print("平均值:",sum(num_list)/len(num_list))