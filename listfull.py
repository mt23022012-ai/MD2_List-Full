#  a = ["Minh","Long","Nam","Hai"]
# for x in range(0,len(a)):
#     print(a[x])

# for x in a:
#     print(x)

# c = []
# for x  in range(5):
#     a = input("Nhập vào đây: ")
#     c.append(a)
# print(c)

# students = input("Nhập vào đây: ").split(",")
# print(students)

# students = list(map(int,input("Nhập vào các phần tử: ").split()))
# print(sum(students)/len(students))

# print(students)
# tong = 0
# for x in students:
#     tong += x
# print(tong/len(students))


n = int(input("Nhập vào số n: "))
numbers=[int(input(f"Nhập vào số {x+1}: ")) for x in range(n)]
mangSoChan = [x for x in numbers if x%2==0]
mangSoLe = [x for x in numbers if x%2!=0]
soChanLonNhat = 0
soLeNhoNhat = 0
if len(mangSoChan) == 0:
    soChanLonNhat = "Mảng không có sỗ chẵn"
else :
    soChanLonNhat = max(mangSoChan)  
if len(mangSoLe) == 0:
    soLeNhoNhat = "Mảng không có số lẻ"
else :
    soLeNhoNhat = min(mangSoLe)
# print(len(mangSoChan))
# print(len(mangSoLe))
mangSoDuong = [x for x in numbers if x>=0]
# print(mangSoDuong)
print(f"Số chẵn lớn nhất là : {soChanLonNhat}; Số lẻ nhỏ nhất là : {soLeNhoNhat}; Số các số chẵn : {len(mangSoChan)}; Số các số lẻ : {len(mangSoLe)}; Mảng sau khi xóa các số âm : {mangSoDuong}  ")

# for x in numbers:
#     if x %2 ==0:
#         mangSoChan.append(x)
# print(max(mangSoChan))


# for x in range(0,n):
    # number=int(input("Nhập số : ",x+1))
    # numbers.append(number)
# print(numbers)