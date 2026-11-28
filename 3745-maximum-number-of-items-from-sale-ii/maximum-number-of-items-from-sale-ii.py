class Solution(object):
    def maximumSaleItems(self, items, budget):
        """
        :type items: List[List[int]]
        :type budget: int
        :rtype: int
        """
        n = len(items)

        freq = [0] * (n + 1)

        for f, p in items:
            freq[f] += 1

        for i in range(1, n + 1):
            for j in range(i * 2, n + 1, i):
                freq[i] += freq[j]

        items.sort(key=lambda x: x[1])

        minPrice = items[0][1]
        ans = 0

        for f, p in items:
            if p >= 2 * minPrice:
                break

            free = freq[f] - 1

            if free <= 0:
                continue

            take = min(budget // p, free)

            ans += 2 * take
            budget -= take * p

        ans += budget // minPrice

        return ans