"""You are given:
A list of words called wordsDict
Many queries asking:
What’s the shortest distance (in indices) between two given words — word1 and word2 — in the list?
"""
from collections import defaultdict
class WordDistance:
    """
    wordsDict = ["practice", "makes", "perfect", "coding", "makes"]
    wordDistance.shortest("coding", "practice") → 3
    """
    def __init__(self, wordsDict):
        self.locations = defaultdict(list)
        for i, word in enumerate(wordsDict):
            self.locations[word].append(i)
        
    def shortest(self, word1, word2):
        loc1, loc2 = self.locations[word1], self.locations[word2]
        i = j = 0
        min_dis = float("inf")
        while i < len(loc1) and j < len(loc2):
            min_dis = min(min_dis, abs(loc1[i] - loc2[j]))
            if loc1[i] < loc2[j]:
                i += 1
            else:
                j += 1
        return min_dis         
