numbers = list(map(int, input().split()))

chetsum = 0
nechetsum = 0

for num in numbers:
    if num % 2 == 0:
        chetsum += num
    else:
        nechetsum += num
print(chetsum, nechetsum)
