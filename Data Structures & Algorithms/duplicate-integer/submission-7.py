"""
Single line solution based on the fact that a set only contains unique values
"""
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return (len(nums) != len(set(nums)))
        