class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        appearances = 0
        for num in nums:
            string = str(num)
            appearances += string.count(str(digit))
        return appearances
