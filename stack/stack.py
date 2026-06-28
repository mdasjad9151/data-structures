class Stack:
    def __init__(self, length):
        self.items = []
        self.length = length

    def push(self, value):
        if len(self.items) >= self.length:
            raise OverflowError("Stack overflow")
        else:
            self.items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        print(self.items)
    
        

if __name__ == "__main__":
    s = Stack(2)

    s.push(10)
    s.push(20)
    s.push(30)

    s.display()      # [10, 20, 30]

    print(s.pop())   # 30
    print(s.peek())  # 20
    print(s.size())  # 2
    print(s.is_empty())  # False