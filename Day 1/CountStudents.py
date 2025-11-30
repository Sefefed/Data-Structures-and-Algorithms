"""The school cafeteria offers circular and square sandwiches at lunch break, referred to by numbers 0 and 1 respectively. All students stand in a queue. Each student either prefers square or circular sandwiches.
"""
from collections import deque
class Solution(object):
    def countStudents(self, students, sandwiches):
        """
        :type students: List[int]
        :type sandwiches: List[int]
        :rtype: int
        """
        queue = deque(students)
        sandwiches = deque(sandwiches)
        rotation_count = 0
        while queue and sandwiches:
            if queue[0] == sandwiches[0]:
                queue.popleft()
                sandwiches.popleft()
                rotation_count = 0
            else:
                queue.append(queue.popleft())    
                rotation_count += 1
            if rotation_count == len(queue):
                break
        return len(queue)            


        