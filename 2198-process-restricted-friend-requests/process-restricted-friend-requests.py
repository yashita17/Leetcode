class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (ru == rx and rv == ry) or (ru == ry and rv == rx):
                    valid = False
                    break

            if valid:
                parent[ru] = rv
                ans.append(True)
            else:
                ans.append(False)

        return ans

        