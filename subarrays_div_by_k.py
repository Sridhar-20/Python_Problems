# Problem: Subarrays Divisible by K
from collections import defaultdict

def subarrays_div_by_k(nums, k):
    prefix_count = defaultdict(int)
    prefix_count[0] = 1
    prefix_sum = 0
    count = 0
    
    for num in nums:
        prefix_sum += num
        mod = prefix_sum % k
        count += prefix_count[mod]
        prefix_count[mod] += 1
    return count

# Example
print(subarrays_div_by_k([4,5,0,-2,-3,1], 5))  # 7
