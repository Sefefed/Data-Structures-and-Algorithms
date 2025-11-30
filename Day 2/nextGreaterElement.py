class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        # Input: nums1 = [4,1,2], nums2 = [1,3,4,2]
        # Output: [-1,3,-1]
        stack = []
        next_greater = {}
        # we use the stack to keep track of numbers with no next greater element
        for num in nums2:
            while stack and num > stack[-1]:
                smaller = stack.pop()
                next_greater[smaller] = num
            stack.append(num) 
        # for the rest part    
        for num in stack:
            next_greater[num] = -1
        return [next_greater[num] for num in nums1]   
        

