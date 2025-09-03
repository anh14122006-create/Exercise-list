import random
lst = [random.randint(1,100) for _ in range(10)]
print('Danh sách 10 số:', lst)

#1. Tính tổng tất cả các phần tử
total = sum(lst)        # Hàm sum() tính tổng tất cả phần tử trong list
print('Bài 1:', total)

#2. Nhân tất cả phần tử trong 1 danh sách
result = 1                 # Khởi tạo biến = 1 (vì nhân)
for n in lst:          # Lặp qua từng phần tử
    result *= n            # Nhân dồn vào biến result
print("Bài 2:", result)

#3. Lấy số lớn nhất từ một danh sách
largest = max(lst)     # Hàm max() lấy số lớn nhất
print("Bài 3:", largest)

#4. Lấy số nhỏ nhất từ một danh sách
smallest = min(lst)    # Hàm min() lấy số nhỏ nhất
print("Bài 4:", smallest)

#5. Đếm số chuỗi có độ dài >= 2 và ký tự đầu,cuối giống nhau
words = ['abc','xyz','aba','1221']
count = 0                 # Biến đếm
for word in words:        # Lặp qua từng chuỗi
    if len(word) >= 2 and word[0] == word[-1]:
        # len(word) >= 2  → độ dài ít nhất 2
        # word[0] == word[-1] → ký tự đầu = ký tự cuối
        count += 1
print("Bài 5:", count)

#6. Sắp xếp danh sách tuple theo phần tử cuối cùng
tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# Dùng sorted(), key=lambda x: x[-1] nghĩa là sắp xếp theo phần tử cuối cùng
sorted_tuples = sorted(tuples, key=lambda x: x[-1])
print("Bài 6:", sorted_tuples)

#7. Loại bỏ phần tử trùng lặp khỏi danh sách
unique = list(set(lst))   # set() loại bỏ trùng lặp, rồi chuyển lại thành list
print("Bài 7:", unique)

#8. Kiểm tra xem 1 danh sách có rỗng hay không
my_list = []
if not my_list:                 # List rỗng sẽ được coi là False
    print("The list is empty")
else:
    print("The list is not empty")

#9. Sao chép hoặc nhân bản 1 danh sách
copy=lst.copy() # hoặc dùng list(lst), lst[:]
print("Bài 9:", copy)

#10. Tìm từ dài hơn n ký tự
words = ['hello','ueh','anh','cuong','banana']
n = int(input('Số ký tự: '))
long_words = [w for w in words if len(w) > n]   # Lọc từ có độ dài > n
print("Words longer than", n, ":", long_words)

#11. 2 danh sách có phần tử chung thì trả về True
def ex11(a,b):
   return any(i in b for i in a) # chỉ cần 1 phần tử chung là True
a=[random.randint(1,100) for _ in range(10)]
b=[random.randint(1,100) for _ in range(10)]
print('Danh sách 1:',a)
print('Danh sách 2:',b)
print('Bài 11:',ex11(a,b))

#12
colors = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Tạo một danh sách mới, chỉ lấy những phần tử không nằm ở vị trí 0, 4, 5
result = []
for i in range(len(colors)):        # duyệt qua từng vị trí trong danh sách
    if i not in (0, 4, 5):          # nếu vị trí không phải 0,4,5 thì giữ lại
        result.append(colors[i])    # thêm phần tử vào danh sách kết quả
print('Bài 12:',result)

# Bài 13
array_3d = []                  # tạo mảng rỗng ban đầu
for i in range(3):              # có 3 "khối"
    block = []                  # mỗi khối là 1 danh sách
    for j in range(4):          # trong khối có 4 hàng
        row = []                # mỗi hàng là 1 danh sách
        for k in range(6):      # mỗi hàng có 6 cột
            row.append('*')     # thêm dấu * vào hàng
        block.append(row)       # thêm hàng vào khối
    array_3d.append(block)      # thêm khối vào mảng 3D

print('Bài 13',array_3d)
# Bài 14
numbers = [1,2,3,4,5,6,7,8,9]

result14 = []
for n in numbers:       # duyệt từng số trong danh sách
    if n % 2 != 0:      # nếu số lẻ (chia 2 dư khác 0)
        result14.append(n)

print('Bài 14:',result14)
# Bài 15
items = [1,2,3,4,5,6,7]
random.shuffle(items)   # hàm shuffle sẽ đảo lộn vị trí ngẫu nhiên
print('Bài 15:',items)

# Bài 16
squares = []
for x in range(1, 31):         # duyệt từ 1 đến 30
    squares.append(x*x)        # bình phương của x

# lấy 5 phần tử đầu tiên + 5 phần tử cuối cùng
result16 = squares[:5] + squares[-5:]

print('Bài 16:',result16)
# Bài 17
def is_prime(n):          # hàm kiểm tra 1 số có nguyên tố không
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):  # chỉ cần kiểm tra đến căn bậc 2
        if n % i == 0:
            return False
    return True

numbers = [3, 5, 7, 13]   # ví dụ

all_prime = True          # giả sử ban đầu là tất cả đều nguyên tố
for num in numbers:
    if not is_prime(num): # nếu gặp số không nguyên tố
        all_prime = False
        break
print('Bài 17:',all_prime)

# Bài 18
import itertools   # thư viện có sẵn giúp làm việc với tổ hợp, hoán vị
data = [1, 2, 3]
# permutations(data) sẽ sinh ra tất cả cách sắp xếp phần tử trong data
perms = itertools.permutations(data)
for p in perms:       # duyệt qua từng hoán vị
    print('Bài 18:',p)

# Bài 19
list1 = [1, 2, 3, 4]
list2 = [2, 4, 6]
# tìm phần tử có trong list1 mà không có trong list2
diff1 = [x for x in list1 if x not in list2]
# tìm phần tử có trong list2 mà không có trong list1
diff2 = [x for x in list2 if x not in list1]
print("Có trong list1 mà không có trong list2:", diff1)
print("Có trong list2 mà không có trong list1:", diff2)

# Bài 20
data = ['a', 'b', 'c', 'd']

for i in range(len(data)):   # duyệt từ 0 đến độ dài - 1
    print("Index:", i, "Value:", data[i])

# Bài 21
chars = ['H', 'e', 'l', 'l', 'o']
result21 = ''.join(chars)   # nối từng phần tử trong list thành 1 chuỗi
print('Bài 21:',result21)

# Bài 22
colors = ['red', 'green', 'blue', 'yellow']
index = colors.index('blue')   # hàm index() tìm vị trí phần tử
print('Bài 22:',index)

# Bài 23
list_2d = [[1,2], [3,4], [5,6]]

flat = []
for sub in list_2d:       # duyệt từng list con
    for item in sub:      # duyệt từng phần tử trong list con
        flat.append(item)
print('Bài 23',flat)

# Bài 24
list1 = [1,2,3]
list2 = [4,5,6]
list1.extend(list2)   # nối list2 vào cuối list1
print('Bài 24:',list1)

# Bài 25
items = [10, 20, 30, 40, 50]
choice = random.choice(items)   # chọn 1 phần tử ngẫu nhiên
print('Bài 25:',choice)

# Bài 26
def circularly_identical(list1, list2):
    if len(list1) != len(list2):
        return False
    double_list = list1 * 2         # nhân đôi list1 để so sánh
    return any(double_list[i:i+len(list2)] == list2 for i in range(len(list1)))
print(circularly_identical([1,2,3,4], [3,4,1,2]))  # True
print(circularly_identical([1,2,3,4], [4,3,2,1]))  # False

# Bài 27
numbers = [5, 1, 8, 3, 2]
numbers.sort()   # sắp xếp tăng dần
print("Bài 27:", numbers[1])

# Bài 28
numbers = [5, 1, 8, 3, 2]
numbers.sort()
print("Bài 28:", numbers[-2])  # lấy phần tử kế cuối

# Bài 29
numbers = [1,2,2,3,4,4,5]
unique = list(set(numbers))   # set tự loại trùng lặp
print('Bài 29:',unique)

# Bài 30
numbers = [1,2,2,3,3,3,4,5]
freq = {}
for n in numbers:
    if n in freq:
        freq[n] += 1
    else:
        freq[n] = 1
print('Bài 30:',freq)

# Bài 31
numbers = [1, 5, 8, 12, 15, 20]
low, high = 5, 15   # khoảng cho trước
count = 0
for n in numbers:
    if low <= n <= high:   # nếu n nằm trong [5,15]
        count += 1
print("Số phần tử trong khoảng:", count)

# Bài 32
def contains_sublist(lst, sub):
    for i in range(len(lst) - len(sub) + 1):   # duyệt đến chỗ đủ chỗ chứa sub
        if lst[i:i+len(sub)] == sub:          # cắt ra và so sánh
            return True
    return False
print(contains_sublist([1,2,3,4,5], [2,3]))   # True
print(contains_sublist([1,2,3,4,5], [3,5]))   # False

# Bài 33
data = [1,2,3]
sublists = []
for i in range(len(data)+1):
    for j in range(i):
        sublists.append(data[j:i])
print('Bài 33:',sublists)

# Bài 34
def sieve(n):
    primes = [True] * (n+1)  # ban đầu giả sử mọi số đều là nguyên tố
    primes[0] = primes[1] = False

    for i in range(2, int(n**0.5)+1):
        if primes[i]:
            for j in range(i*i, n+1, i):   # đánh dấu bội số của i
                primes[j] = False

    return [i for i, is_prime in enumerate(primes) if is_prime]

print('Bài 34:',sieve(30))

# Bài 35
data = ['x', 'y']
n = 3
result35 = []
for item in data:
    for i in range(1, n+1):
        result.append(item + str(i))
print('bài 35:',result35)

# Bài 36
x = [1,2,3]
print("ID của biến x:", id(x))

# Bài 37
list1 = [1,2,3,4]
list2 = [3,4,5,6]
common = []
for x in list1:
    if x in list2:
        common.append(x)
print('Bài 37:',common)

# Bài 38
data = [1,2,3,4,5,6]
for i in range(0, len(data)-1, 2):  # nhảy 2 bước
    data[i], data[i+1] = data[i+1], data[i]
print('Badi 38:',data)

# Bài 39
digits = [1,2,3,4]

number = int(''.join(map(str, digits)))  # chuyển số thành chuỗi rồi ghép lại
print(number)

#Bài 40
from collections import defaultdict   # Import defaultdict để tạo dictionary mặc định có list

words = ["apple", "banana", "cherry", "apricot", "blueberry", "carrot"]
# Tạo 1 list gồm nhiều từ

split_dict = defaultdict(list)   # Dictionary mặc định mỗi key là 1 list rỗng

for word in words:               # Lặp qua từng từ trong list words
    split_dict[word[0]].append(word)
    # word[0] lấy ký tự đầu tiên của từ (a, b, c,...)
    # Sau đó thêm từ đó vào list ứng với key đó

print('Bài 40:',dict(split_dict))  # In ra dictionary đã tạo, chuyển về dict thường cho dễ đọc

#Bài 41
list1, list2, list3 = [], [], []   # Tạo 3 list rỗng

for i in range(1, 10):             # Lặp từ 1 đến 9
    if i % 3 == 1:                 # Nếu chia 3 dư 1 → cho vào list1
        list1.append(i)
    elif i % 3 == 2:               # Nếu chia 3 dư 2 → cho vào list2
        list2.append(i)
    else:                          # Nếu chia hết cho 3 → cho vào list3
        list3.append(i)

print('Bài 41:',list1, list2, list3)         # In ra 3 list

#Bài 42
list_a = [1, 2, 3, 4, 5]   # List 1
list_b = [2, 3, 4, 6]      # List 2

missing = set(list_a) - set(list_b)   # Phần tử có trong list_a nhưng không có trong list_b
additional = set(list_b) - set(list_a) # Phần tử có trong list_b nhưng không có trong list_a

print("Missing in list_b:", missing)
print("Additional in list_b:", additional)

#Bài 43
my_list = [10, 20, 30]   # Tạo 1 list

a, b, c = my_list        # Gán lần lượt phần tử list vào 3 biến a, b, c

print('Bài 43:',a, b, c)           # In ra 10 20 30

#Bài 44
nums = [1,2,3,4,5,6,7,8,9,10,11,12]   # Tạo list từ 1 → 12

groups = [nums[i:i+5] for i in range(0, len(nums), 5)]
# Dùng list comprehension:
# i chạy từ 0 đến độ dài của nums, bước nhảy 5
# nums[i:i+5] lấy 5 phần tử liên tiếp bắt đầu từ i

print('Bài 44:',groups)

#Bài 45
pair = [(1, 2), (3, 4), (2, 3), (1, 2)]
# List chứa nhiều cặp (tuple)

unique_sorted = sorted(set(x for tup in pair for x in tup))
# Duyệt qua từng tuple (tup), rồi từng số trong tuple (x)
# set(...) để loại bỏ trùng lặp
# sorted(...) để sắp xếp tăng dần

print('Bài 45:',unique_sorted)

#Bài 46
data = [10, 11, 12, 13, 14, 15]
odd_items = [x for x in data if x % 2 != 0]
# Dùng list comprehension → chọn số lẻ (chia 2 dư 1)

print('Bài 46:',odd_items)

#Bài 47
nums = [1, 2, 3]    # List gốc
inserted = []       # List mới để chứa kết quả

for n in nums:
    inserted.append(0)   # Thêm số 0 trước
    inserted.append(n)   # Rồi thêm phần tử gốc

print('bài 47:',inserted)

#Bài 48
nested = [[1, 2], [3, 4], [5, 6]]   # List lồng nhau

for sublist in nested:   # Lặp qua từng list con
    print('Bài 48:',sublist)       # In mỗi list trên 1 dòng

#Bài 49
keys = ["name", "age"]                # Các khóa (keys) cho dictionary
values = [["Alice", 25], ["Bob", 30]] # Danh sách giá trị

list_of_dicts = [dict(zip(keys, v)) for v in values]
# zip(keys, v) ghép key với value thành cặp
# dict(...) biến thành dictionary
# list comprehension chạy cho từng v trong values

print('Bài 49:',list_of_dicts)

#Bài 50

# Tạo một list chứa nhiều dictionary
students = [
    {"name": "Alice", "age": 25, "score": {"math": 90, "english": 85}},
    {"name": "Bob", "age": 22, "score": {"math": 78, "english": 88}},
    {"name": "Charlie", "age": 23, "score": {"math": 85, "english": 82}}
]

# Sắp xếp list theo tuổi (age)
sorted_by_age = sorted(students, key=lambda x: x["age"])
print("Sorted by age:")
for student in sorted_by_age:
    print(student)

# Sắp xếp list theo điểm Toán (math) trong nested dictionary "score"
sorted_by_math = sorted(students, key=lambda x: x["score"]["math"], reverse=True)
print("\nSorted by math score (descending):")
for student in sorted_by_math:
    print(student)
