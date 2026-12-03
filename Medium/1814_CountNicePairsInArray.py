class Solution:
    def countNicePairs(self, nums: list[int]) -> int:
        def rev(n):
            return int(str(n) [::-1])
        count = 0
        freq = {}
        for i in range(len(nums)):
            pairsum = nums[i] - rev(nums[i])
            freq[pairsum] = freq.get(pairsum,0) + 1
        for val in freq.values():
            count += (val * (val - 1)) // 2
        return count % (10**9 + 7)
