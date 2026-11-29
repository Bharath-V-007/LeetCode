class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        result = (26 ** k) * (25 ** (n-k))
        return result % (10**9 + 7)
