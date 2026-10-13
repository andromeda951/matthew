# Inisialisasi list dan mengakses value list pada index tertentu

#       0    1    2   3   4
nums = [90, 100, 85, 99, 85]

print(nums)
print(nums[0])
print(nums[4])
print()

# // inisialisasi semua index list dengan nilai 0
mylist = []
for i in range(5):
    mylist.append(i)
    
print(mylist)
print()

mylist = [1,8,2,7,5]
for i in range(5):
    print(mylist[i])

print()
# inisialisasi semua index list dengan pembacaan pada input
# mylist = []
# for i in range(5):
#     x = input()
#     mylist.append(x)
    
# print(mylist)
# print()
    
# # // jumlahkan element list sebanyak n
mylist = [1,6,3,2,8]
total = 0
for i in range(len(mylist)):
    total += mylist[i]
    
# i=0   total=0+1=1
# i=1   total=1+6=7
# i=2   total=total+mylist[2]
# i=3   total=total+mylist[3]
# i=4   total=total+mylist[4]
    
print("total =", total)
print("rata-rata =", total/len(mylist))
print()

mylist = [1,2,3]
# print(mylist[5]) # IndexError: list index out of range

print("old len=", len(mylist))
mylist.append(100)
print(mylist)
print("new len=", len(mylist))