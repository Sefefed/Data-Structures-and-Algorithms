class Solution(object):
      def next_greater_elements_circular(nums):
        n = len(nums)
        result = [-1] * n
        stack = []

        for i in range(2 * n - 1, -1, -1):
            num = nums[i % n]

            while stack and stack[-1] <= num:
                stack.pop()

            if i < n and stack:
                result[i] = stack[-1]

            stack.append(num)

        return result
