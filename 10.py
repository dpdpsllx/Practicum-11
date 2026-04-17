lst1 = list(map(int, input().split()))
lst2 = list(map(int, input().split()))
l = int(input())
r = int(input())

part = lst1[l-1:r]
del lst1[l-1:r]
lst2 += part[::-1]

print(lst1)
print(lst2)
