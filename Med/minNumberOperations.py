"""You are given an integer array target. You have an integer array initial of the same size as target with all elements initially zeros.
"""
from typing import List
class Solution:
  def minNumberOperations(self, target: List[int]) -> int:
    """
    transform initial to target with min number of operations
    """
    operations = target[0]
    for i in range(1, len(target)):
      if target[i] > target[i - 1]:
        operations += target[i] - target[i - 1]
    return operations