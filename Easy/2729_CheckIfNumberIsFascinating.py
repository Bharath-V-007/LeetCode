class Solution:
    def isFascinating(self, n: int) -> bool:
        string = str(n) + str(2 * n) + str(3 * n)
        strset = set(string)
        return len(string) == len(strset) and '0' not in strset
