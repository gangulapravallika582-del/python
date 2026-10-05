# Single pipeline using
# from functools import reduce
#
# numbers = [5, 10, 15, 20, 25, 30]
#
# result = reduce(
#     lambda x, y: x + y,
#     filter(
#         lambda x: x % 5 == 0,
#         map(lambda x: x * x, numbers)
#     )
# )
#
#  print(result)


# Remove all vowels from a string
# s = "Programming"
#
# result = "".join(filter(lambda x: x.lower() not in "aeiou", s))
#
# # print(result)

# Use reduce() to find the largest number dynamically
# from functools import reduce
#
# lst = list(map(int, input().split()))
#
# largest = reduce(lambda x, y: x if x > y else y, lst)
#
# print(largest)

# Use map() with a
# # lst = [[1, 2], [3, 4], [5, 6]]
# #
# # result = list(map(lambda x: list(map(lambda y: y + 5, x)), lst))
# #
# # print(result)

# Use filter()
# d = {"apple": 100, "banana": 40, "cherry": 150}
#
# result = list(filter(lambda k: d[k] > 50, d))
#
# print(result)

# map() with two lists
# a = [1, 2, 3, 4]
# b = [10, 20, 30, 40]
#
# result = list(map(lambda x, y: x + y, a, b))
#
# print(result)
#
# If the lists are unequal
# a = [1, 2, 3, 4]
# b = [10, 20]
#
# result = list(map(lambda x, y: x + y, a, b)
#
# 3. filter() with logical condition
# nums = [12, 15, 7, 18, 20, 21, 25]
#
# result = list(filter(lambda x: (x % 3 == 0) != (x % 5 == 0), nums))
#
# print(result)
#
#
# 4. reduce() with an initial value
# from functools import reduce
#
# nums = [1, 2, 3, 4]
#
# result = reduce(lambda x, y: x + y, nums, 10)
#
# print(result)
#
#
# 5. map() with list.append()
# nums = [[1, 2], [3, 4], [5, 6]]
#
# result = list(map(lambda x: x.append(10), nums))
#
# print("Result:", result)
# print("Nums:", nums)


# from functools import reduce
#
# sales = [
#     {"item": "Pen", "price": 10, "qty": 5},
#     {"item": "Bag", "price": 500, "qty": 0},
#     {"item": "Book", "price": 120, "qty": 3},
#     {"item": "Eraser", "price": 5, "qty": 10},
# ]
#
# grand_total = reduce(
#     lambda x, y: x + y,
#     map(
#         lambda s: s["price"] * s["qty"],
#         filter(lambda s: s["qty"] != 0, sales)
#     )
# )
#
# print("Grand Total Revenue:", grand_total)


# students = [
#     {"name": "Ravi", "score": 45},
#     {"name": "Sneha", "score": 78},
#     {"name": "Kiran", "score": 60},
#     {"name": "Divya", "score": 92}
# ]
#
# result = sorted(
#     map(
#         lambda x: {**x, "grade": "Pass"},
#         filter(lambda x: x["score"] >= 60, students)
#     ),
#     key=lambda x: x["score"],
#     reverse=True
# )
#
# print(result)


# filter() and lambda.
# logs = [
#     "09:15 [INFO] Server started",
#     "13:42 [ERROR] Disk full",
#     "11:50 [ERROR] Timeout",
#     "15:03 [INFO] Request OK",
#     "14:20 [ERROR] DB connection lost",
# ]
#
# error_logs = list(filter(lambda x: "[ERROR]" in x, logs))
#
# print(error_logs)

# Use map() with id()
# nums = [10, 350, 10, 350, 20]
# addresses = list(map(id, nums))
# print(addresses)

# Using str
# result = list(map(str, [1, 2, 3]))
# print(result)
# Using lambda
# result = list(map(lambda x: str(x), [1, 2, 3]))
# print(result)

# def dec(x):
#     def inner(y):
#         print(x+y)
#         return y
#     return inner

# k = dec(50)
# print(k(30))
# print(k._closure_)
# print(k._closure_[0].cell_contents)
# k._closure_[0].cell_contents = 100
# print(k._closure_[0].cell_contents)
# print(k(30))
