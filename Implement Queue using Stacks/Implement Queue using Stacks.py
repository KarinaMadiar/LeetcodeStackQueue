class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, x):
        new_node = ListNode(x)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if not self.top:
            return None
        val = self.top.val
        self.top = self.top.next
        self._size -= 1
        return val

    def peek(self):
        return self.top.val if self.top else None

    def is_empty(self):
        return self.top is None

class MyQueue:

    def __init__(self):
        self.stack_in = []
        self.stack_out = []
    def push(self, x: int) -> None:
        self.stack_in.append(x)

    def pop(self) -> int:
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out.pop()
    def peek(self) -> int:
        if not self.stack_out:
            while self.stack_in:
                self.stack_out.append(self.stack_in.pop())
        return self.stack_out[-1]

    def empty(self) -> bool:
        return not self.stack_out and not self.stack_in


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
