nums = []
for i in range(10):
    x = int(input())
    nums.append(x)

newnums = []
for i in range(8):
    newnums.append(nums[i] + nums[i + 1])
print(newnums)
