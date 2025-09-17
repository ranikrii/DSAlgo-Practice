'''Given a binary array nums, return the maximum number of consecutive 1's in the array.
Input: nums = [1,1,0,1,1,1]
Output: 3
'''

from typing import List
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maximum = 0
        count = 0
        for i in nums:
            if i == 1:
                count += 1
                maximum = max(maximum,count)
            else:
                count = 0
        return maximum
if __name__ == "__main__":
    a = [1,3,5,1,4,1,1,1,5]
    print(Solution().findMaxConsecutiveOnes(a))
