import math
def luas():
    l = int(input())
    t = int(input())
    luas = 1/2*l*t
    print(f"luas = {luas}")

# function luas segitiga dgn parameter 
def luas2(x,y):
    luas = 1/2*x*y
    print(f"Luas = {luas}")

# myabs(x) = |x|

# Buat function myabs(7.2)=7.2 atau myabs(-5.3)=5.3
def myabs(x):
    if x < 0: 
        return -x
    
    return x

# Buat function is_odd(6)=False  atau is_odd(3)=True
def is_odd(x):
    if x % 2 == 0:
        return False
    else:
        return True
    
# Buat function find_max(77, 12)=77,  find_max(7, 12)=12
def find_max(x,y):
    if x>y:
        return x
    else:
        return y

# find_max3(4,9,1)=9
def find_max3(a,b,c):
    return find_max(find_max(a,b),c)

    
# f(x)=|2x| + 2|√x - 5| + 5
# f(1)=|2*1| + 2|√1 - 5| + 5
def f(x):
    return abs(x*2) +2* abs(math.sqrt(x) - 5)+5


# say_hello(andro, meda) print "Hi andro meda"
# say_hello(budi, santoso) print "Hi budi santoso"
def say_hello(nama , blakang):
    print("hi" , nama, blakang)


# hitung_mean([1,2,3,4])=2.5;
def hitung_mean(angka):
    return sum(angka)/len(angka)
    
print(hitung_mean([1,2,3,4,5,6]))
print(hitung_mean([1,2,3,4]))




# say_hello("andro","meda")

# print(f(1))

# print(find_max3(1,2,3))
# print(find_max3(9,2,3))



# f(x) = 2x
# f(5) = 2*5=10
# f(f(5)) = f(10) = 2*10=20

# a = int(input())
# b = int(input())
# print(find_max(a,b) * 10)

# result = find_max(3, 9)
# print(result)


# print(f"iss__odd = {is_odd(3)}")
# print(f"iss__odd = {is_odd(2)}")

# + - * / %


# print(f"myabs = {myabs(-5.3)}")
# print(f"myabs = {myabs(5.3)}")




# a = int(input())
# b = int(input())
# luas2(a, b)




# def luas():
#     p = int(input())
#     l = int(input())
#     luas = p*l
#     print(f"luas = {luas}")


# def luas2(p, l):
#     print(f"luas = {p*l}")

# luas2(6,3)

# def f(x):
#     return 2*x

# # f(x) = 2x
# # f(5) = 10


# print(f(5))

# result = f(3)
# print(result)


    