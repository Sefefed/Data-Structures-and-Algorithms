"""You’re given a 2D vector (a list of lists), like:
vec = [[1,2],[3],[4,5,6]]

You need to flatten it — make it behave like a single list — but without creating a new flattened list at once.
You must design a class that provides:
next() → returns the next element
hasNext() → returns True if there are more elements to return
"""
from typing import List
class Vector2D:
  def __init__(self, vec: List[List[int]]):
    self.vec = vec 
    self.row = 0
    self.col = 0
  def hasNext(self) -> bool:
    while self.row < len(self.vec) and self.col == len(self.vec[self.row]):
      self.row += 1
      self.col = 0
    return self.row < len(self.vec)
  def next(self) -> int:
    if not self.hasNext():
      return None
    val = self.vec[self.row][self.col]
    self.col += 1
    return val

