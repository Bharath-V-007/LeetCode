class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        freq = {}
        for num in nums:
            if num % 2 == 0:
                freq[num] = freq.get(num,0) + 1
        result = -1
        seen = 0
        for key,val in freq.items():
            if val > seen:
                result = key
                seen = val
            elif val == seen and (result == -1 or key < result):
                result = key
        return result
