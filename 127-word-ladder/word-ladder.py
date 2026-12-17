class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        words = set(wordList)
        if endWord not in words:
            return 0
        que = deque([(beginWord, 1)])
        while que:
            curr, level = que.popleft()
            if curr == endWord:
                return level
            for i in range(len(curr)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    if ch == curr[i]:
                        continue
                    new = curr[:i] + ch + curr[i+1:]
                    if new in words:
                        que.append((new, level+1))
                        words.remove(new)
        return 0        