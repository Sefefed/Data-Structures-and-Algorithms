""" Here is the problem description for leetcode problem 1086 exactly similar to the one found in leetcode main site.
Problem 1086: High Five
Given a list of the scores of different students, items, where items[i] = [IDi, scorei] represents one score from a student with IDi. Calculate each student's top five average.
Return the answer as an array of pairs result, where result[j] = [IDj, topFiveAveragej] represents the student with IDj and their top five average. Sort result by IDj in increasing order.
A student's top five average is calculated by taking the sum of their top five scores and dividing it by 5 using integer division.
Example 1:
Input: items = [[1,91],[1,92],[2,93],[2,97],[1,60],[2,77],[1,65],[1,87],[1,100],[2,100],[2,76]]
Output: [[1,87],[2,88]]
Explanation:
The student with ID = 1 got scores 91, 92, 60, 65, 87, and 100. Their top five average is (100 + 92 + 91 + 87 + 65) / 5 = 87.
The student with ID = 2 got scores 93, 97, 77, 100, and 76. Their top five average is (100 + 97 + 93 + 77 + 76) / 5 = 88.
Constraints:
1 <= items.length <= 1000
items[i].length == 2
1 <= IDi <= 1000
0 <= scorei <= 100
"""
# Here is the skeleton without implementation just like leetcode main site: The one found in leetcode main site
import heapq
class Solution:
    def highFive(self, items: list[list[int]]) -> list[list[int]]:
        """
        :type items: List[List[int]]
        :rtype: List[List[int]]
        """
        # we can use a dictionary from student to min_heap of the scores to help us do different operations on it
        scores = {}
        # Here is the implementation for a dict of student to a min heap of the top 5 scores given there
        for student, score in items:
            if student not in scores:
                scores[student] = []
            heapq.heappush(scores[student], score)    
            if len(scores[student]) > 5:
                heapq.heappop(scores[student])
        # now we are expected to make the result array
        result = []        
        for student in sorted(scores.keys()):
            avg = sum(scores[student]) // 5
            result.append([student, avg])
        return result    

            


