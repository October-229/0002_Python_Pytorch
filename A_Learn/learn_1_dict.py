#键值对,哈希表,明确关键找键值(key:value)
# key必须是不可变类型(string\int\float\tuple)不能是list\set\dict
# value的类型不固定可以是int\float\string等等
A_1={"张三": 324 , "李四" : 542, "王五": 'time'}#同一字典内value类型也可以不一样
A_2={ "张三": 324 , "李四" : 542,"王五":'time',"李四":700 }
B=dict()
C={}
print(A_1)
print(A_1["李四"])
print(A_2["李四"])
print(type(B))
print(type(C))
#由于关键词不可重复,一点出现关键词重复,后出现的重复的关键词的键值会覆盖前面的
#且,由于关键词唯一,当定义时出现重复,两条记录算做一条
#增删改查
#增+改,如果没有则增加,如果有则修改
B["1"]=123
B["2"]=234
B["3"]=345
B["4"]=456
print(B)
B["2"]=432
print(B)

#删
B.pop("2")#删除2并返回响应的Value
print(B)
del B["4"]
print(B)

#查
print(f"{A_1["张三"]}")
print(f"{A_1.get("李四")}")
print(f"{A_2.keys()}")
print(f"{A_2.values()}")
print(f"{A_2.items()}")


A_2.pop("李四")#删除2并返回响应的Value
print(A_2)#当出现重复关键值时,两个都删除掉
# del A_2["李四"]
# print(A_2)

