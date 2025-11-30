""" Here is the problem description for leetcode problem 716 exactly similar to the one found in leetcode main site.
Problem 716: Max Stack
Design a max stack that supports push, pop, top, peekMax and popMax.
Example 1:
Input:
["MaxStack","push","push","push","top","popMax","top","peekMax
","pop","top"]
Output:
[null,null,null,null,5,5,1,5,1,3]
Explanation:
MaxStack stack = new MaxStack();
stack.push(5);
stack.push(1);
stack.push(5);
stack.top(); -> 5
stack.popMax(); -> 5
stack.top(); -> 1
stack.peekMax(); -> 5
stack.pop(); -> 1
stack.top(); -> 3
Constraints:
-10^7 <= x <= 10^7
-1e4 <= Number of operations <= 1e4
-1e4 <= popMax operations <= 1e4
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
class MaxStack:
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)
        if not self.max_stack or x >= self.max_stack[-1]:
            self.max_stack.append(x)

    def pop(self) -> int:
        if not self.stack:
            return None
        top = self.stack.pop()
        if top == self.max_stack[-1]:
            self.max_stack.pop()
        return top    

    def top(self) -> int:
        if not self.stack:
            return None
        return self.stack[-1]

    def peekMax(self) -> int:
        if not self.max_stack:
            return None
        return self.max_stack[-1]

    def popMax(self) -> int:
        if not self.max_stack:
            return None
        max_value = self.max_stack.pop()
        buffer = []
        while self.stack[-1] != max_value:
            buffer.append(self.stack.pop())
        self.stack.pop()  # Remove the max Value
        while buffer:
            self.push(buffer.pop())
        return max_value