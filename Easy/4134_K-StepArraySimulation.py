class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        for _ in range(k):
            updated = []
            for i in range(n):
                num = nums[i]
                if i > 0 and nums[i] > nums[i-1]:
                    num += 1
                if i < n-1 and nums[i] <= nums[i+1]:
                    num -= 1
                updated.append(num)
            nums = updated
        return nums
