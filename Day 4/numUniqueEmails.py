"""
Every valid email consists of a local name and a domain name, separated by the '@' sign. Besides lowercase letters, the email may contain one or more '.' or '+'.
"""
class Solution(object):
    def numUniqueEmails(self, emails):
        """
        :type emails: List[str]
        :rtype: int
        """
        # Input: emails = ["test.email+alex@leetcode.com","test.e.mail+bob.cathy@leetcode.com","testemail+david@lee.tcode.com"]
        # Output: 2
        # Algorithms:
        # 1. use a set to keep track of the unique email addresses
        # 2. normalize the local name and add to the domain name
        # 3. return the length of the sets to know the exact number of the length of valid emails
        seen = set()
        for email in emails:
            local, domain = email.split('@')
            local = local.split('+')[0]
            local = local.replace('.', '')
            normalized = local + '@' + domain
            seen.add(normalized)
        return len(seen) 