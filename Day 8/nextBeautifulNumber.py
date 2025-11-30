class Solution(object):
    def nextBeautifulNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        def isBalanced(x):
            count = [0] * 10
            for d in str(x):
                d = int(d)
                if d == 0:
                    return False
                count[d] += 1
            for d in range(0, 10):
                if count[d] != 0 and count[d] != d:
                    return False
            return True
        n += 1
        while True:
            if isBalanced(n):
                return n
            n += 1   
        
            