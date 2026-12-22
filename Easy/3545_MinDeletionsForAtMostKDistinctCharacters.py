class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        distinct = {}
        for ch in s:
            distinct[ch] = distinct.get(ch,0) + 1
        freq = sorted(distinct.values(), reverse = True)
        return sum(freq[k:])
