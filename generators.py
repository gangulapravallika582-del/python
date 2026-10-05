# Generator for prime numbers
# gen fun
# def prime_numbers():
#     num = 2
#
#     while True:
#         prime = True
#
#         for i in range(2, num):
#             if num % i == 0:
#                 prime = False
#                 break
#
#         if prime:
#             yield num
#
#         num += 1
# primes = prime_numbers()
# print("First 10 primes:")
# for i in range(10):
#     print(next(primes))
# def running_total(numbers):
#     total = 0
#     for num in numbers:
#         total += num
#         yield total
# print("Running total:")
# for value in running_total([1, 3, 5, 2]):
#     print(value)

# import sys
# import time
#
#
# # List-based function
# def square_list(n):
#     result = []
#
#     for i in range(n):
#         result.append(i * i)
#
#     return result
#
#
# # Generator function
# def square_generator(n):
#     for i in range(n):
#         yield i * i
#
#
# # Compare memory and time
# for n in [1000, 100000]:
#
#     print("\nN =", n)
#
#     # List
#     start = time.perf_counter()
#     numbers = square_list(n)
#     list_time = time.perf_counter() - start
#
#     list_memory = sys.getsizeof(numbers)
#
#     # Generator
#     start = time.perf_counter()
#     gen = square_generator(n)
#     gen_time = time.perf_counter() - start
#
#     gen_memory = sys.getsizeof(gen)
#
#     print("List memory:", list_memory, "bytes")
#     print("Generator memory:", gen_memory, "bytes")
#
#     print("List time:", list_time)
#     print("Generator time:", gen_time)

# Generator to yield digits from an integer
# def digits(n):
#     for digit in str(n):
#         yield int(digit)
# num = 12345
# for d in digits(num):
#     print(d)

# Generator for cumulative sum
# def cumulative_sum(numbers):
#     total = 0
#
#     for num in numbers:
#         total = total + num
#         yield total
# numbers = [1, 2, 3]
# for value in cumulative_sum(numbers):
#     print(value)

# Generator to yield vowels from a string
# def vowels(text):
#     for char in text:
#         if char.lower() in "aeiou":
#             yield char
#
#
# text = "Hello World"
#
# for v in vowels(text):
#     print(v)

# running maximum from a list
# def running_maximum(numbers):
#     maximum = numbers[0]
#
#     for num in numbers:
#         if num > maximum:
#             maximum = num
#         yield maximum
#
#
# numbers = [3, 1, 4, 2]
#
# for value in running_maximum(numbers):
#     print(value)

# 1 to n
# def numbers(n):
#     for i in range(1, n + 1):
#         yield i
#
#
# n = int(input("Enter N: "))
#
# for num in numbers(n):
#     print(num)

# n to 1
# def numbers(n):
#     for i in range(n, 0, -1):
#         yield i
#
#
# n = int(input("Enter N: "))
#
# for num in numbers(n):
#     print(num)

# def even_numbers(n):
#     for i in range(1, n + 1):
#         if i % 2 == 0:
#             yield i
#
#
# n = int(input("Enter N: "))
#
# for num in even_numbers(n):
#     print(num)

# character of a string.
# def characters(text):
#     for char in text:
#         yield char
#
#
# text = input("Enter a string: ")
# for char in characters(text):
#     print(char)

# string in reverse order
# def reverse_characters(text):
#     for i in range(len(text) - 1, -1, -1):
#         yield text[i]
# text = input("Enter a string: ")
# for char in reverse_characters(text):
#     print(char)

# vowels from a string.
# def vowels(text):
#     for char in text:
#         if char.lower() in "aeiou":
#             yield char
# text = input("Enter a string: ")
#
# for char in vowels(text):
#     print(char)

# digits present in a string.
# def digits(text):
#     for char in text:
#         if char.isdigit():
#             yield char
# text = input("Enter a string: ")
#
# for digit in digits(text):
#     print(digit)

# square of each element in a list.
# def square(numbers):
#     for num in numbers:
#         yield num * num
#
# numbers = [1, 2, 3, 4, 5]
#
# for i in square(numbers):
#     print(i)

# digits from an integer one by one.
# def digits(n):
#     for digit in str(n):
#         yield digit
#
#
# n = int(input("Enter a number: "))
#
# for digit in digits(n):
#     print(digit)

# cumulative sum of numbers in a list.
# def cumulative_sum(numbers):
#     total = 0
#
#     for num in numbers:
#         total = total + num
#         yield total
# numbers = [1, 2, 3]
# for value in cumulative_sum(numbers):
#     print(value)