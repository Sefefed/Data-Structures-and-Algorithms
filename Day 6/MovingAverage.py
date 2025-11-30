"""
You need to design a class that calculates the moving average of the last n integers from a stream of numbers.
Each time you receive a new number,
you return the average of the most recent n numbers (or fewer, if the stream has less than n numbers so far).
"""
from collections import deque
class Solution(object):
   def __init__(self, size):
      self.queue = deque()
      self.size = size
      self.window_sum = 0.0
   def next(self, val):
      self.window_sum += val
      self.queue.append(val)
      if len(self.queue) > self.size:
         self.window_sum -= self.queue.popleft()
      return self.window_sum / len(self.queue)  
         

