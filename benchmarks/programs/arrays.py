scores = [85, 92, 78, 95, 88]
total = 0
for s in scores:
    total += s
print(total)
print(len(scores))

nums = [5, 2, 8, 1, 9]
for a in range(len(nums)):
    for b in range(len(nums) - 1 - a):
        if nums[b] > nums[b + 1]:
            nums[b], nums[b + 1] = nums[b + 1], nums[b]
for n in nums:
    print(n)
