class MyQueue:

    def __init__(self):
        self.val=[]
        self.qu=[]
        

    def push(self, x: int) -> None:
        self.val.append(x)

    def pop(self) -> int:
        if not self.qu:
            while self.val:
                self.qu.append(self.val.pop())
        return self.qu.pop()
        

    def peek(self) -> int:
        if not self.qu:
            while self.val:
                self.qu.append(self.val.pop())
        return self.qu[-1]
        

    def empty(self) -> bool:
        if not self.qu:
            while self.val:
                self.qu.append(self.val.pop())
        if self.qu:
            return False
        else:
            return True
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()