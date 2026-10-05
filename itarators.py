# class Numbers:
#     def __init__(self, n):
#         self.n = n
#         self.current=1
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current<=self.n:
#             value=self.current
#             self.current+=1
#             return value
#         else:
#             raise StopIteration
# n=int(input())
# numbers=Numbers(n)
# for i in numbers:
#     print(i)

# class Numbers:
#     def __init__(self,n):
#         self.n = n
#         self.current=n
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.current>=1:
#             value=self.current
#             self.current-=1
#             return value
#         else:
#             raise StopIteration
# n=int(input())
# number=Numbers(n)
# for i in number:
#     print(i)

# class EvenNum:
#     def __init__(self,n):
#         self.n=n
#         self.current=2
#         self.count=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.count<self.n:
#             value=self.current
#             self.current+=2
#             self.count+=1
#             return value
#         else:
#             raise StopIteration
# n=int(input())
# numbers=EvenNum(n)
# for i in numbers:
#     print(i)

# class OddNum:
#     def __init__(self,n):
#         self.n=n
#         self.current=1
#         self.count=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.count<self.n:
#             value=self.current
#             self.current+=2
#             self.count+=1
#             return value
#         else:
#             raise StopIteration
# n=int(input())
# numbers=OddNum(n)
# for i in numbers:
#     print(i)

# class Even:
#     def __init__(self,l):
#         self.l=l
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.l):
#             value=self.l[self.index]
#             self.index+=1
#             if value%2==0:
#                 return value
#         raise StopIteration
# l=[20,2,4,6,7,1,3,3]
# numbers=Even(l)
# for i in numbers:
#     print(i)

# class Odd:
#     def __init__(self,l):
#         self.l=l
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.l):
#             value=self.l[self.index]
#             self.index+=1
#             if value%2==1:
#                 return value
#         raise StopIteration
# l=[2,3,4,5,6,7,8,9]
# numbers=Odd(l)
# for i in numbers:
#     print(i)

# class Positive:
#     def __init__(self,l):
#         self.l=l
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.l):
#             value=self.l[self.index]
#             self.index+=1
#             if value>0:
#                 return value
#         raise StopIteration
# l=[-1,-2,3,4,-5]
# numbers=Positive(l)
# for i in numbers:
#     print(i)

# class String:
#     def __init__(self,st):
#         self.st=st
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.st):
#             value=self.st[self.index]
#             self.index+=1
#             return value
#         raise StopIteration
# st="Hello"
# characters=String(st)
# for i in characters:
#     print(i)

# class RevStr:
#     def __init__(self,st):
#         self.st=st
#         self.index=len(self.st)-1
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index>=0:
#             value=self.st[self.index]
#             self.index-=1
#             return value
#         else:
#             raise StopIteration
# st=RevStr("Pravi")
# for i in st:
#     print(i)

# class IndexedIterator:
#
#     def __init__(self, items):
#         self.items = items
#         self.index = 0
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#
#         if self.index < len(self.items):
#             value = (self.index, self.items[self.index])
#             self.index += 1
#             return value
#         else:
#             raise StopIteration
#
#
# numbers = [10, 20, 30, 40, 50]
#
# items = IndexedIterator(numbers)
#
# for index, value in items:
#     print(index, value)


# class WordIterator:
#     def __init__(self, sentence):
#         self.words = sentence.split()
#         self.index = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index < len(self.words):
#             word = self.words[self.index]
#             self.index += 1
#             return word
#         else:
#             raise StopIteration
# sentence = input("Enter a sentence: ")
# words = WordIterator(sentence)
# for word in words:
#     print(word)

# even indicate of a string

# class String:
#     def __init__(self,st):
#         self.st=st
#         self.index=0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         while self.index<len(self.st):
#             if self.index%2==0:
#                 value=self.st[self.index]
#                 self.index+=1
#                 return value
#             self.index+=1
#         raise StopIteration
# st="helloyy"
# characters=String(st)
# for i in characters:
#     print(i)

# inter and next
# def simulate_for_loop(iterable):
#     i = 0
#     my_iter = iter(iterable)
#
#     while True:
#         try:
#             value = next(my_iter)
#             print(i, value)
#             i += 1
#         except StopIteration:
#             break
# print("List:")
# simulate_for_loop([10, 20, 30])
# print("String:")
# simulate_for_loop("ABC")
# print("Range:")
# simulate_for_loop(range(3))

# class EvenNumbers:
#     def __init__(self, start, count):
#         self.start = start
#         self.count = count
#         self.current = start
#         self.num = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.num == self.count:
#             raise StopIteration
#         value = self.current
#         if value % 2 != 0:
#             value += 1
#         self.current = value + 2
#         self.num += 1
#         return value
# print("Using for loop:")
# for n in EvenNumbers(3, 5):
#     print(n)
# print("Using next():")
# obj = EvenNumbers(2, 3)
# print(next(obj))
# print(next(obj))
# print(next(obj))
# print("__iter__ returns self:", iter(obj) is obj)