"""You’re given:
An integer array nums.
A singly-linked list with head head.
Your task: remove all nodes from the linked list whose values appear in nums, and return the new head of the modified list.
"""
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next
from typing import List
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        removeNums = set(nums)
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        while prev.next:
            if prev.next.value in removeNums:
                prev.next = prev.next.next
            else:
                prev = prev.next    
        return dummy.next       