class MyHashMap:

    def __init__(self):
        self.lst=[]
        
    def put(self, key: int, value: int) -> None:
        val = [key,value]

        if len(self.lst) == 0:
            self.lst.append(val)
        # Check if the key already exists then update    
        for temp in self.lst:
            if temp[0]== key:
                temp[1]= value
                return
        # if key doesnt exist append the pair
        self.lst.append(val)

    def get(self, key: int) -> int:
        for temp in self.lst:
            if temp[0]== key:
                return temp[1]
        return -1
        
    def remove(self, key: int) -> None:
        
        # check if the key exists then return the value
        for temp in self.lst:
            if temp[0]== key:
                self.lst.remove(temp)
                return
        return
            

        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# key,value = 1,1
# obj.put(key,value)
# print(obj)
# print(obj.get(key))
# # param_2 = obj.get(key)
# # obj.remove(key)