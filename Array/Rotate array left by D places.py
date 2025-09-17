'''Given an integer array nums, rotate the array to the left by k steps, where k is non-negative.
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]

Note: Order matters!
full → k → rest → Right rotation
k → rest → full → Left rotation
'''

from typing import List
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k % n   
        def reverse(l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l, r = l+1, r-1
        reverse(0, k-1)   # left o to k rotate
        reverse(k, n-1)    # right reamining element rotate
        reverse(0, n-1)    #full rotate
        return nums
if __name__ == "__main__":
    a = [12,3,5,21,32,12,14,32,4,2,10]
    b = 3
    print(Solution().rotate(a,b))