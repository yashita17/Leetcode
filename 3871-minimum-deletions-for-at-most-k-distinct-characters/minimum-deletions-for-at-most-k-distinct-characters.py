class Solution(object):
    def minDeletion(self, s, k):
        freq = Counter(s)
        arr = sorted(freq.values())
        if len(arr)<= k:
            return 0
        dlt = len(arr)-k
        return sum(arr[:dlt])

        