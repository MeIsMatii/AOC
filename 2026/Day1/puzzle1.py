file = "input.txt"

nums = {}


file = open(file, "r")
for line in file.readlines():
    if int(line) in nums:
        nums[int(line)] = nums[int(line)] +1
    else:
        nums[int(line)] = 1
    

top3 = {}
for key in sorted(nums, key=nums.get, reverse=True)[:3]:
    top3[key] = nums[key]

        


print(top3)
total_mult = 1
for k in top3.keys():
    total_mult *= k
    
print(total_mult)
file.close()
