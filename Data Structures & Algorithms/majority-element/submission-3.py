class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n=len(nums)
        ans = 0
        target = math.floor(n/2)
        hashmap={}
        for val in nums:
            if val in hashmap.keys():
                hashmap[val] += 1
            else:
                hashmap[val] =1

        for key, val in hashmap.items():
            if val > target:
                ans = key
        return ans
