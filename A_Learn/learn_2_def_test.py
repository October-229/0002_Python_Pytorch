from torch.utils.cpp_extension import min_supported_cpython


def triangle_area(l, h):
    return l*h/2
def yuanyin(strings):
    temp=0
    for c in strings:
        if c in 'aeiouAEIOU':
            temp+=1
    return temp
def calc_socre(socre_list):
    max_s=max(socre_list)
    min_s=min(socre_list)
    avg_s=round(sum(socre_list)/len(socre_list),1)
    return max_s,min_s,avg_s

area=triangle_area(4,6)
print(f"三角形的面积为{area}")

strings="abcedfghijklmnopqrstuvwxyzA"
print(f"元音字母个数为{yuanyin(strings)}")

s_list=[557,447,775,665,576,546,754,564,750,346]
max,min,avg=calc_socre(s_list)
print(max,min,avg)

