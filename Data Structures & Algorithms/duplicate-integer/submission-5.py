class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ans=False
        hashmap={}
        if len(nums)==0:
            return ans
        for val in nums:
            if val in hashmap.keys():
                ans=True
                return ans
            else:
                hashmap[val]=1
        return ans
        
        
        