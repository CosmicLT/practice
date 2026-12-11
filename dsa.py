# "reverse a string"
# a="reverse a string"
# print(a[::-1])

# "is palindrome"
# a="naman"
# b=a[::-1]
# count=0
# for i in range(len(a)//2):
#     if a[i]==b[i]:
#         count=count+1
# if count == len(a):
#     print("True")
# else:
#     print("false")

# "Find duplicates in a list without using built-in set"
# l=[3,6,4,4,2,3,2,4,6,]
# h=[]
# j=[]
# for i in range(len(l)):
#     if l[i] in h:
#         print("false")
#         j.append(l[i])

#     h.append(l[i])


# "two sum problem"
# k=[1,2,3,4,5,6,7,8]
# t=9
# h={}
# for i in range(len(k)):
#      c = t - k[i]
#      if c in h:
#          print(c,h[c])
#          break
#      h[k[i]]=c
     
# # Count frequency of each element in a list (without Counter from collections).
# l=[1,2,3,4,5,6,5,4,6,5,6,4,6,7,5,7,5,4,7,4,6]
# d={}
# for i in range(len(l)):
#     if l[i] in d{}:
#         d[l[i]]=d[l[i]]+1
#     d[l[i]]=0
# print(d)
# # Find the maximum and minimum in a list (without built-in max() or min()).
# l=[1,2,3,4,5,6,5,4,6,5,6,4,6,7,5,7,5,4,7,4,6]
# l.sort()
# min=l[0]
# max=l[::-1]
# print(f"max : {max} , min :{min}")
# # Remove duplicates while keeping order.
# l=[1,2,3,4,5,6,5,4,6,5,6,4,6,7,5,7,5,4,7,4,6]
# d=[]
# for i in range(len(l)):
#     if l[i] in d:
#         l.pop(i)
#     else:
#         d.append(l[i])
# Check if two strings are anagrams
from collections import defaultdict
a="cat"
b="tac"
print(sorted(a))
# d={}
# for i in range(len(a)):
#     if l[i] in d:
#         d[l[i]]=d[l[i]]+1
#     else:
