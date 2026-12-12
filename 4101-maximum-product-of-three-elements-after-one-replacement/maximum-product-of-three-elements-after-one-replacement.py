class Solution(object):
    def maxProduct(self, nums):
        nums.sort(key=abs, reverse=True)
        return abs(nums[0] * nums[1]) * 100000
        