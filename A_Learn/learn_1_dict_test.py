menu="""
#######购物车系统#######
1.                 添加购物车
2.                 修改购物车
3.                 删除购物车
4.                 查询购物车
5.                 退出购物车
####################
"""
print(f"{menu}")
Shopping_cart={}
while True:
    x=int(input("请输入你要进行的操作:"))
    match x:
        case 1:#增加商品
            name=input("请输入商品名称:")
            prise=input("请输入商品价格:")
            num=int(input("请输入购买的数量:"))
            #如果商品存在则不支持添加
            if name in Shopping_cart:
                print("该商品已存在,请重新选择")
            else :
                Shopping_cart[name]={"Prise":prise,"Num":num}
                print("商品添加完毕:")
        case 2:#修改商品
            change_name=input("请输入你要修改的商品名称:")
            if change_name not in Shopping_cart:
                print("商品不存在,请重新选择")
            else:
                change_prise=input("请输入修改后的价格:")
                change_num=input("请输入商品数量:")
                Shopping_cart[change_name]={"Prise":change_prise,"Num":change_num}
        case 3:#删除商品
            Del_name=input("请输入你要删除的商品名称:")
            if Del_name not in Shopping_cart:
                print("商品不存在,请重新选择")
            else:
                Shopping_cart.pop(Del_name)  # 删除2并返回响应的Value
        case 4:#查询商品
            select_name=input("请输入你要查询的商品名称(全部商品、商品名称):")
            if select_name in "全部商品":
                print(f"{select_name}")
            elif select_name in "商品名称":
                print(f"{Shopping_cart.get(select_name)}")
        case 5:#退出购物车
            print("感谢您的使用 ! ! !")
            break
        case _:
            print("非法操作,不支持 ! ! !")
            pass
