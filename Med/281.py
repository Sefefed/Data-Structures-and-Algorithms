"""
You have two lists (or vectors) of integers, say v1 and v2.
You need to design a class ZigzagIterator with these functionalities:
Constructor ZigzagIterator(v1, v2): initializes with the two lists.
next(): returns the next integer in the “zigzag” order.
hasNext(): returns true if there are still numbers left to return, false otherwise.
Zigzag order means: take one element from v1, then one from v2, then back to v1, then v2, … until one list is exhausted, then continue with the other list.
"""
# we need to implement zigzag iteration
class ZigzagIterator:
    def __init__(self, v1, v2):
        self.v1 = v1
        self.v2 = v2
        self.i = 0
        self.j = 0 # pointers to the two vector
        self.turn = 0
    def next(self):
        # we need to assume there is a next iteration
        if self.turn == 0:
            if self.i < len(self.v1):
                val = self.v1[i]
                self.i += 1
            else:
                val = self.v2[j]
                self.j += 1
            self.turn = 1        
        else:
            if self.j < len(self.v2):
                val = self.v2[j]
                self.j += 1
            else:
                val = self.v1[i]
                self.i += 1
            self.turn = 0        
        return val
    def hasNext(self):
        return self.i < len(self.v1) or self.j < len(self.v2)
            
    