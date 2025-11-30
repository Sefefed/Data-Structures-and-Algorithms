""" Problem Statement for leetcode problem 359: Logger Rate Limiter
Design a logger system that receives a stream of messages along with their timestamps. Each unique message should only be printed at most every 10 seconds (i.e., a message printed at timestamp t will prevent other identical messages from being printed until timestamp t + 10).
All messages will come in chronological order. Several messages may arrive at the same timestamp.
"""

class Logger:

    def __init__(self):
     self.messages = {}

    def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
        if message not in self.messages:
           self.messages[message] = timestamp
           return True
        else:
             if timestamp - self.messages[message] >= 10:
                self.messages[message] = timestamp
                return True
             
