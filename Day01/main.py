import math

nums = list(map(int, open('input.txt').read().split()))

d = {}
for x in set(nums):
    d[x] = nums.count(x)

result1 = math.prod(sorted(d, key=d.get, reverse=True)[0:3])
result2 = math.prod(sorted(d, key=d.get)[0:3])

print(result1)
print(result2)