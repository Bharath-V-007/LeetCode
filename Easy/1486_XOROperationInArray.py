class Solution:
    def xorOperation(self, n: int, start: int) -> int:
        result = 0
        i = start
        while n > 0:
            result ^= i
            i += 2
            n -= 1
        return result
