class Solution(object):
    def isPrefixString(self, s, words):
        curr = ""
        for w in words:
            curr += w
            if curr == s:
                return True
            if len(curr)> len(s):
                return False
        return False
        