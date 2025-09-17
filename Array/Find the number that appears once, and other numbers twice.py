'''Given a non-empty array of integers nums, every element appears twice except for one. Find that single one.
You must implement a solution with a linear runtime complexity and use only constant extra space.
Input: nums = [2,2,1], Output: 1'''

from typing import List
class Solution:
    def appears(self,nums):
        result = 0 
        for num in nums:
            result ^= num
        return result
if __name__ == "__main__":
    a = [2,2,4,6,6,4,5]
    print(Solution().appears(a))