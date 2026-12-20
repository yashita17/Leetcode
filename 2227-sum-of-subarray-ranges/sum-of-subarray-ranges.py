class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)

        def calc(maximum):
            st = []
            total = 0

            for i in range(n + 1):
                while st and (i == n or
                    (nums[st[-1]] <= nums[i] if maximum
                     else nums[st[-1]] >= nums[i])):

                    mid = st.pop()
                    left = st[-1] if st else -1
                    total += nums[mid] * (mid-left) * (i-mid)

                st.append(i)

            return total
        return calc(True)- calc(False)
        