import sys
file_name = sys.argv[1]
nums = []
with open(file_name, "r") as file:
    for line in file:
        nums.append(int(line))
nums.sort()
median = nums[len(nums) // 2]
moves = 0
for num in nums:
    moves += abs(num - median)
print(moves)