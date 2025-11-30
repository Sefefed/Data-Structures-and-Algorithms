""" Here is the problem description for leetcode problem 170 exactly similar to the one found in leetcode main site.
Problem 170: Two Sum III - Data structure design
Design and implement a TwoSum class. It should support the following operations: add and find.
add - Add the number to an internal data structure.
find - Find if there exists any pair of numbers which sum is equal to the value.
Example 1:
add(1); add(3); add(5);
find(4) -> true
find(7) -> false
Example 2:
add(3); add(1); add(2);
find(3) -> true
find(6) -> false
Constraints:
-10^5 <= number <= 10^5
-2^31 <= value <= 2^31 - 1
-10^4 <= add, find operations <= 10^4
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
from collections import defaultdict 
class TwoSum:
    def __init__(self):
        """
        Initialize your data structure here.
        """
        self.count = {}


    def add(self, number: int) -> None:
        """
        Add the number to an internal data structure..
        :type number: int
        :rtype: void
        """
        self.count[number] = self.count.get(number, 0) + 1

    def find(self, value: int) -> bool:
        """
        Find if there exists any pair of numbers which sum is equal to the value.
        :type value: int
        :rtype: bool
        """
        for num in self.count:
            target = value - num
            if target in self.count:
                if target != num or self.count[num] > 1:
                    return True

        return False