class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans=[]
        n = len(nums)
        if len(nums)> 0:
            for count in range(2*n):
                if count < n:
                    ans.append(nums[count])
                else:
                    ans.append(nums[count - n])
            return ans    
        else:
            return nums
        