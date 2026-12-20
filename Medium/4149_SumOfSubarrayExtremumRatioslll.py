class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        result = 0
        count = 1
        for i in range(1,len(nums)):
            if nums[i] == nums[i-1]:
                count += 1
            else:
                result += (count * (count + 1)) // 2
                count = 1
        result += (count * (count + 1)) // 2
        return result
