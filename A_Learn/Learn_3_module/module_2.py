#__all__这个可以去定义所有可引用的函数名
#比如function1,2,3被定义在all里面,在main中使用import *时function3,PI,Name不会被main感知到
#
__all__=["function1","function2","PI","function3"]
def function1():
    print("- "*30)

def function2():
    print("+ " * 30)
def function3():
    print("* "*30)
def function4():
    print("= " * 30)

PI:float =3.1415926
Name:str ="石页页"

#测试函数
#__name__:Python中的内置变量,表示当前模块的名字
#(直接运行当前模块,__name__的值为"__main__";当该模块被导入时,__name__的值就是模块名)
#在module_1_main和module_2中都跑一遍就清楚了
#注意下面的那两条if条件

if __name__  ==  "__main__" :
    function2()
