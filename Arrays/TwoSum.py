# Problem: Two Sum
# Approach: Hash Map
#
# Explanation:
# Traverse the array and calculate the complement (target - current number).
# If the complement already exists in the hash map, return its index
# and the current index. Otherwise, store the number and its index.
#
# Time Complexity: O(n) - We traverse the array only once.
# Space Complexity: O(n) - The hash map stores at most n elements.
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq={}
        for i in range(len(nums)):
            differ=target-nums[i]
            if differ  not in freq:
                freq[nums[i]]=i
            else:
                return i,freq[differ]
