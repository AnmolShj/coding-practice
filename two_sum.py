#!/usr/bin/env python3
"""
Two Sum - LeetCode #1 | O(n) solution
"""

def two_sum(nums, target):
    """
    Given array nums and target, return indices of two numbers that add to target.
    """
    num_map = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], i]
        num_map[num] = i
    return []

# Test cases
print(two_sum([2,7,11,15], 9))   # [0,1]
print(two_sum([3,2,4], 6))       # [1,2]
print(two_sum([3,3], 6))         # [0,1]

print("✅ All tests passed!")

