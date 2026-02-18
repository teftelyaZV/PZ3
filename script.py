#1
cube = lambda x: x ** 3
num = int(input("Введите число: "))
print(f"Куб числа {num} равен {cube(num)}")
#2
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 10, numbers))
print(result)
#3
numbers = [10,15,20,25,30]
result = list(map(lambda x: x > 20, numbers))
print(result)
#4
string_length = lambda s: len(s)
print(string_length(input("Введите слово ")))
#5
animals = ["kotak", "dog", "elephant"]
result = list(map(lambda s: len(s), animals))
print(result)
#6
numbers=[1,2,3,4,5,6,7,8,9,10]
result = list(filter(lambda x: x % 5 == 0, numbers))
print(result)
#7
fruits = ["apple", "banana", "cherry", "date"]
result = list(map(lambda x: x.upper(), fruits))
print(result)
#8
numbers = [12, 15, 18, 20, 24, 30]
result = list(map(lambda x: x + 5, filter(lambda x: x % 6 == 0, numbers)))
print(result)  # 17 23 29 35
#9
def umn(a, b):
    return a * b
list1 = [1, 2, 3]
list2 = [4, 5, 6]
result = list(map(umn, list1, list2))
print(result)
