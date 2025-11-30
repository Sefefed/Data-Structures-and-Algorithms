"""You’re given:
A list of words: wordsDict
Two words: word1 and word2
You must find the minimum distance (in indices) between them in the list.
✅ Difference from problem 243:
Here, word1 and word2 can be the same word — that’s the tricky part.
"""
class Solution(object):
    def shortestWordDistance(self, wordsDict, word1, word2):
        minDis = float("inf")
        index1, index2 = -1, -1
        for i, word in enumerate(wordsDict):
            if word == word1:
                if word1 == word2 and index1 != -1:
                    minDis = min(minDis, i - index1)
                index1 = i
            elif word == word2:
                index2 = i
            if index1 != -1 and index2 != -1 and word1 != word2:
                minDis  = min(minDis, abs(index1 - index2))
        return minDis if minDis != float("inf") else -1
