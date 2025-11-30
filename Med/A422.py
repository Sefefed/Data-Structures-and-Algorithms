""" 422.Valid Word Square:
A valid word square is a square grid of words such that the words read the same horizontally and vertically. Given a list of strings words, return true if the words form a valid word square.
For example, the word sequence ["abcd", "bnrt", "crmy", "dtye"] forms a valid word square because:
  a b c d
  b n r t
  c r m y
  d t y e
  and each column reads the same as the corresponding row.
  a b c d
  b n r t
  c r m y
  d t y e
  However, the word sequence ["abcd", "bnrt", "crm", "dt"] does not form a valid word square because the third row and third column do not match.
Constraints:
1 <= words.length <= 500
1 <= words[i].length <= 500

"""
# give me the skeleton of the code only without any implementation
# here is the algorithm you can use to implement the function:
# 1. Iterate through each word in the list using its index i.
# 2. For each character in the word at index i, use its index j to:
#   a. Check if j is within the bounds of the list of words.
#   b. Check if i is within the bounds of the word at index j. # this step is unclear can you clarify it? # This step checks if the current row index i is less than the length of the word at index j, ensuring that we do not attempt to access an index that is out of bounds for that word.
#   c. Compare the character at words[i][j] with words[j][i].
# 3. If any of the checks fail or the characters do not match, return False.
# 4. If all characters match for all words, return True.
from typing import List
class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for i in range(len(words)):
            for j in range(len(words[i])):
                if j >= len(words) or i >= len(words[j]) or words[i][j] != words[j][i]:
                    return False
        return True
class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for i in range(len(words)):
            for j in range(len(words[i])):
                if j >= len(words) or i >= len(words[j]) or words[i][j] != words[j][i]:
                    return False
        return True
    
