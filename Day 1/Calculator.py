"""Given a string s which represents an expression, evaluate this expression and return its value. 
The integer division should truncate toward zero.
"""
class Solution:
    def calculate(self, s):
        stack = []
        num = 0
        sign = '+'
        s = s.replace(" ", "")

        for i, c in enumerate(s):
            if c.isdigit():
                num = num * 10 + int(c)

            if c in '+-*/' or i == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack[-1] = stack[-1] * num
                elif sign == '/':
                    top = stack[-1]
                    if top < 0:
                        stack[-1] = -(-top // num)
                    else:
                        stack[-1] = top // num

                sign = c
                num = 0

        return sum(stack)
