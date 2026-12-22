from collections import deque, defaultdict
class Solution(object):
    def findLadders(self, beginWord, endWord, wordList):
        words = set(wordList)

        if endWord not in words:
            return []

        words.discard(beginWord)

        parent = defaultdict(list)
        que = deque([beginWord])
        found = False

        while que and not found:
            vis = set()

            for _ in range(len(que)):
                curr = que.popleft()

                for i in range(len(curr)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":

                        if ch == curr[i]:
                            continue

                        new = curr[:i] + ch + curr[i+1:]

                        if new in words:
                            parent[new].append(curr)

                            if new not in vis:
                                vis.add(new)
                                que.append(new)

                            if new == endWord:
                                found = True

            words -= vis

        ans = []
        path = [endWord]

        def dfs(word):
            if word == beginWord:
                ans.append(path[::-1])
                return

            for p in parent[word]:
                path.append(p)
                dfs(p)
                path.pop()

        if found:
            dfs(endWord)

        return ans


        