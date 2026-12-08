class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_avg = float('inf')
        n = len(nums)
        total = sum(nums)
        index , prefix = 0 , 0
        for i in range(n):
            prefix += nums[i]
            if i == n-1:
                avg = prefix // (i+1)
            else:
                avg = abs(prefix // (i+1) - (total - prefix) // (n-i-1))
            if avg < min_avg:
                index = i
                min_avg = avg
        return index
