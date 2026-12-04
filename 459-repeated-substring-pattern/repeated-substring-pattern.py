class Solution(object):
    def repeatedSubstringPattern(self, s):
        """
        :type s: str
        :rtype: bool
        """
        n=len(s)
        for i in range(1,n):
            if n%i==0:
                string=s[:i]
                if string *(n//i)==s:
                    return True
        return False            