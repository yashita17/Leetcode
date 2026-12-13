class Solution(object):
    def replaceDigits(self, s):
        n = len(s)
        s1 = list(s)
        for i in range(n):
            if i%2 != 0:
                s1[i] = chr(ord(s[i-1])+int(s[i]))
        return "".join(s1)
        