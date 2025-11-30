"""
You need to design a Logger system that decides whether a message should be printed or not, based on the last time it was printed.
"""
class Logger:
  """
  Each unique message should only be printed at most every 10 seconds.
  logger = Logger()
  logger.shouldPrintMessage(1, "foo") returns true
  logger.shouldPrintMessage(2, "bar") returns true
  logger.shouldPrintMessage(3, "foo") returns false
  logger.shouldPrintMessage(8, "bar") returns false
  logger.shouldPrintMessage(10, "foo") returns false
  """
  def __init__(self):
    self.msg_dict = {}
  def shouldPrintMessage(self, timestamp: int, message: str) -> bool:
    if message not in self.msg_dict:
      self.msg_dict[message] = timestamp
      return True
    if timestamp - self.msg_dict[message] >= 10:
      self.msg_dict[message] = timestamp
      return True
    return False 
  # Your Logger object will be instantiated and called as such:
  # obj = Logger()
  # param_1 = obj.shouldPrintMessage(timestamp,message)
  