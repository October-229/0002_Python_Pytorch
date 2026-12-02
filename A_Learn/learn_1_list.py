 #创建一个列表
list_name=[12,89,78,999,45,23,67,56,34]

#列表的封装函数,可直接调用的 .函数

print(list_name)
#在列表尾部追加元素
list_name.append(1000)
print(list_name)
#在指定脚标前插入该元素
list_name.insert(5,999)
print(list_name)
#删除表中从前向后遍历第一个和该值相等的元素
list_name.remove(999)
print(list_name)
#删除列表中指定脚标的元素,不提供脚标则默认删除最后一个
list_name.pop()
print(list_name)
list_name.pop(0)
print(list_name)
#对元素列表进行排序,列表元素数据类型一致才行
list_name.sort()
print(list_name)
#反转列表元素,无需数据类型一致
list_name.reverse()
print(list_name)


