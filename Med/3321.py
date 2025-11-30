"""You are given an array nums of n integers and two integers k and x.

The x-sum of an array is calculated by the following procedure:

Count the occurrences of all elements in the array.
Keep only the occurrences of the top x most frequent elements. If two elements have the same number of occurrences, the element with the bigger value is considered more frequent.
Calculate the sum of the resulting array.
Note that if an array has less than x distinct elements, its x-sum is the sum of the array.

Return an integer array answer of length n - k + 1 where answer[i] is the x-sum of the subarray nums[i..i + k - 1].

 

Example 1:

Input: nums = [1,1,2,2,3,4,2,3], k = 6, x = 2

Output: [6,10,12]

Explanation:

For subarray [1, 1, 2, 2, 3, 4], only elements 1 and 2 will be kept in the resulting array. Hence, answer[0] = 1 + 1 + 2 + 2.
For subarray [1, 2, 2, 3, 4, 2], only elements 2 and 4 will be kept in the resulting array. Hence, answer[1] = 2 + 2 + 2 + 4. Note that 4 is kept in the array since it is bigger than 3 and 1 which occur the same number of times.
For subarray [2, 2, 3, 4, 2, 3], only elements 2 and 3 are kept in the resulting array. Hence, answer[2] = 2 + 2 + 2 + 3 + 3.
Example 2:

Input: nums = [3,8,7,8,7,5], k = 2, x = 2

Output: [11,15,15,15,12]

Explanation:

Since k == x, answer[i] is equal to the sum of the subarray nums[i..i + k - 1].

 

Constraints:

nums.length == n
1 <= n <= 105
1 <= nums[i] <= 109
1 <= x <= k <= nums.length
"""
from collections import defaultdict
import heapq
from typing import List
class Solution:
    def getSubarrayXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        freq = defaultdict(int)
        for i in range(k):
            freq[nums[i]] += 1

        def compute_x_sum():
            min_heap = []
            for num, count in freq.items():
                heapq.heappush(min_heap, (count, num))
                if len(min_heap) > x:
                    heapq.heappop(min_heap)
            return sum(count * num for count, num in min_heap)

        result = [compute_x_sum()]

        for i in range(k, n):
            freq[nums[i - k]] -= 1
            if freq[nums[i - k]] == 0:
                del freq[nums[i - k]]
            freq[nums[i]] += 1
            result.append(compute_x_sum())

        return result

# the above solution time limit exceeded, below is an optimized version
from collections import defaultdict
import bisect
from typing import List
class Solution:
    def getSubarrayXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        freq = defaultdict(int)
        count_map = defaultdict(list)
        sorted_counts = []

        for i in range(k):
            freq[nums[i]] += 1

        for num, count in freq.items():
            count_map[count].append(num)

        for count in count_map:
            bisect.insort(sorted_counts, count)

        def compute_x_sum():
            total = 0
            remaining = x
            for count in reversed(sorted_counts):
                nums_with_count = sorted(count_map[count], reverse=True)
                for num in nums_with_count:
                    if remaining == 0:
                        return total
                    total += count * num
                    remaining -= 1
            return total

        result = [compute_x_sum()]

        for i in range(k, n):
            old_num = nums[i - k]
            new_num = nums[i]

            old_count = freq[old_num]
            freq[old_num] -= 1
            new_count_old_num = freq[old_num]

            count_map[old_count].remove(old_num)
            if not count_map[old_count]:
                del count_map[old_count]
                sorted_counts.remove(old_count)

            if new_count_old_num > 0:
                count_map[new_count_old_num].append(old_num)
                if new_count_old_num not in sorted_counts:
                    bisect.insort(sorted_counts, new_count_old_num)

            freq[new_num] += 1
            new_count_new_num = freq[new_num]

            if new_count_new_num - 1 in count_map:
                count_map[new_count_new_num - 1].remove(new_num)
                if not count_map[new_count_new_num - 1]:
                    del count_map[new_count_new_num - 1]
                    sorted_counts.remove(new_count_new_num - 1)

            count_map[new_count_new_num].append(new_num)
            if new_count_new_num not in sorted_counts:
                bisect.insort(sorted_counts, new_count_new_num)

            result.append(compute_x_sum())

        return result