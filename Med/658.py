"""658. Find K Closet Elements
Given a sorted integer array arr, two integers k and x, return the k closest integers to x in the array. The result should also be sorted in ascending order.
"""
class Solution:
  def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
    left, right = 0, len(arr) - 1
    while right - left + 1 > k:
      if abs(arr[left] - x) > abs(arr[right] - x):
        left += 1
      else:
        right -= 1
    return arr[left: right + 1]      

