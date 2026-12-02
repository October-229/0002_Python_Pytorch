#元组 有序,可重复,不可修改
tpl1=(5,8,4,7,6,12,43,12,10,8,5,4,5,12,84)
#元素可以重复
tpl2=()
t3=tuple()

num=tpl1.count(5)
print(f"5出现了{num}次")
x=tpl1.index(12)
print(f"12第一次出现的索引位置是{x}(第一次出现的位置)")

print(tpl1)
print(type(tpl1[0]))
#索引访问
print(tpl1[0])
print(tpl1[-1])

#tpl1(0)=100
#会报错

#切片
print(tpl1[0:5:1])#从0号到4号,一共5个元素打印,步频为1,共打印5个
print(tpl1[0:5:2])#从0号到5号,一共5个元素打印,步频为2,共打印3个
print(tpl1[6:10:1])#从6号到10号,一共5个元素打印,步频为1,共打印5个

#解包
x,*y,z=tpl1


print(x)
print(y)
print(z)
