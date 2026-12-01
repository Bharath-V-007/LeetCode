class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        left = 0
        total = sum(nums)
        result = [0] * len(nums)
        for i in range(len(nums)):
            result[i] = abs(2 * left - total + nums[i])
            left += nums[i]
        return result
