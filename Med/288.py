"""
You are asked to design a class that checks if a given word’s abbreviation is unique within a dictionary of words.
"""
class ValidWordAbbr(object):
    def __init__(self, dictionary):
        self.abbr_dict = {}
        for word in dictionary:
            abbr = self.getAbbr(word)
            if abbr not in self.abbr_dict:
                self.abbr_dict[abbr] = set()
            self.abbr_dict[abbr].add(word)    
            
    def getAbbr(self, word):
        if len(word) <= 2:
            return word
        return word[0] + str(len(word) - 2) + word[-1]
    def isUnique(self, word):
        abbr = self.getAbbr(word)
        if abbr not in self.abbr_dict:
            return True
        words = self.abbr_dict[abbr]
        return word in words and len(words) == 1
        