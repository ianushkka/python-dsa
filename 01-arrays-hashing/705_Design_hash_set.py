# OOPs,hashing,linked list - topics (not covered yet)
class MyHashSet:

    class Node :
        def __init__(self,key):
            self.key=key
            self.next=None

    def __init__(self):
        self.size = 1000
        self.table = [self.Node(-1) for _ in range(self.size)]  # dummies
        

    def add(self, key: int) -> None:
        index=key%len(self.table)
        start=self.table[index]
        
        while(start.next!=None) :
            if(start.next.key==key) :
                return
            start=start.next
        
        start.next=self.Node(key)

    def remove(self, key: int) -> None:
        index=key%len(self.table)
        
        start=self.table[index]
        # param_3 = obj.contains(key)
        while(start.next!=None) :
            if(start.next.key==key) :
                start.next=start.next.next
                return
            start=start.next
        
        

    def contains(self, key: int) -> bool:
        index=key%len(self.table)

        start=self.table[index]
        
        while(start.next!=None) :
            if(start.next.key==key) :
                return True

            start=start.next

        return False  

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
