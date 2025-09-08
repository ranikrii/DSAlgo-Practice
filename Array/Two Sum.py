'''Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
You can return the answer in any order.
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Solution 1: Hash Table
We can use the hash table seen to store the array value and the corresponding subscript.
Traverse the array nums, when you find target - nums[i] in the hash table, it means that the target value is found, and the index of target - nums[i] and 
i are returned.
The time complexity is O(n), space complexity is o(n), where n is length of array'''



class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            diff = target - nums[i]
            if diff in seen:
                return [seen[diff],i]
            seen[n] = i
        return []
 