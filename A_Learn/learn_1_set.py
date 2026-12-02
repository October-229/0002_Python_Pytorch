#无序,不可重复,可修改

"""
疑问点1,在定义时可以重复,输出时会去重,那么在我将数据插入集合时会去重吗
"""

S1={"A","B","C","D","E","F"}
S2={"A","B","F","G","H","I","A","B"}
S3=set()

print(S1)#输出无序
print(S2)#输出时自动去重
print(S3)
print(type(S3))

"""----------------------------------------------------------------------------"""
S3.add(1)
S3.add(1)#不会插入进去
S3.add(1)#不会插入进去
print(S3)
S3.remove(1)
print(S3)
S3.add(1)
S3.add(2)
S3.add(3)
S3.add(4)
e=S3.pop()
print(e)
print(S3)
S3.clear()
print(S3)
print(f"在S1不在S2中的元素{S1.difference(S2)}")
print(f"在S2不在S1中的元素{S2.difference(S1)}")
print(f"S1与S2的并集{S1.union(S2)}")
print(f"S1与S2的交集{S1.intersection(S2)}")
print((f"{S2.intersection_update(S1)}"))

