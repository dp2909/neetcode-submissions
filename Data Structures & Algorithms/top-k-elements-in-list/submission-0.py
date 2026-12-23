class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        freq = [[] for i in range(len(nums)+1)]

        # Create frequency map of each element
        for n in nums:
            if n in count.keys():
                count[n]+=1
            else:
                count[n]=1
        # Create freq list of each element
        for key, val in count.items():
            freq[val].append(key)

        res=[]
        for i in range(len(freq)-1,0,-1):
            for c in freq[i]:
                res.append(c)
                if len(res)==k:
                    return res
        