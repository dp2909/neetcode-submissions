class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        def freqMap(param):
            count=[0]*26
            for c in param:
                count[ord(c)-ord("a")]+=1
            return count
        smap,tmap = freqMap(s),freqMap(t)
        return (smap==tmap)
        