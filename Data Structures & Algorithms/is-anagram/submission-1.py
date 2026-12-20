class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False

        # Creating alphabet frequency map of both string
        def freqMap(val):
            counter = {}
            for i in range(len(val)):
                if val[i] not in counter.keys():
                    counter[val[i]]=1
                else:
                    counter[val[i]]+=1
            return counter

        maps = freqMap(s)
        mapt = freqMap(t)

        # Checking if both the maps are exactly equal to each other
        def checkMap(param1, param2):
            flag = False
            for key, val in param1.items():
                if key in param2.keys() and param2[key] == val:
                    flag=True
                else:
                    return False
            return flag

        maps_flag_chk= checkMap(maps,mapt)
        mapt_flag_chk= checkMap(mapt,maps)

        if maps_flag_chk is True and mapt_flag_chk is True:
            return True
        else:
            return False
        