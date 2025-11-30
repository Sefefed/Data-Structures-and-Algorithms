"""Given a list of strings, group all strings that belong to the same shifting sequence."""
class Solution(object):
    from collections import defaultdict
    def groupStrings(self, strings):
        """
        :type strings: List[str]
        :rtype: List[List[str]]
        """
        # Input: ["abc", "bcd", "acef", "xyz", "az", "ba", "a", "z"]

        # Output:
        #  [
        #    ["abc","bcd","xyz"],
        #    ["az","ba"],
        #    ["acef"],
        #    ["a","z"]
        #  ]
        # initialize a dictionary to keep track of group strings by the same shift pattern
        # for each string -> compute its pattern(tuple -> key) -> Append each string to its corr key
        # return list of grouped strings
        groups = defaultdict(list)
        for str in strings:
            pattern = []
            for i in range(len(str)):
                diff = (ord(str[i]) - ord(str[0])) % 26
                pattern.append(diff)
            key = tuple(pattern)
            groups[key].append(str)
        return groups.values()
                
            



        

