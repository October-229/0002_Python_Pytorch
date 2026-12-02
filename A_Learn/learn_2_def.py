def circle_area_len(r):
    return 3.14*r*r,round(3.14*2*r,1),1
#round(a,b)该函数将a这个浮点数保留b位小数
#多个返回值可以被一个变量接受,接受的数据以元组的形式存储
al=circle_area_len(5)
a,*b=circle_area_len(10)#解包
print(al)
print(type(al))
print(a)
print(b)
print(type(a))
print(type(b))

