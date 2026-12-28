class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cand = nums[0]
        count = 0
        for num in nums:
            if cand == num:
                count += 1
            else:
                count -= 1
            if count == 0:
                cand = num
                count = 1
        return cand
