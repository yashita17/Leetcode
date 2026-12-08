class Solution(object):
    def minimumAverageDifference(self, nums):
        total = sum(nums)
        leftSum = 0
        mini = float('inf')
        ans = 0
        n = len(nums)

        for i in range(n):
            leftSum += nums[i]
            leftAvg = leftSum // (i + 1)

            if i == n - 1:
                rightAvg = 0
            else:
                rightSum = total - leftSum
                rightAvg = rightSum // (n - i - 1)

            diff = abs(leftAvg - rightAvg)

            if diff < mini:
                mini = diff
                ans = i

        return ans
        