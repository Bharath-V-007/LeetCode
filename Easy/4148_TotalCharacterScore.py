class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        occur = {}
        for ch in word:
            occur[ch] = occur.get(ch,0) + 1
        limit = {key : val for key,val in zip(chars,limits)}
        points = 0
        for ch in limit.keys():
            if ch in occur:
                points += min(limit[ch],occur[ch])
        return points
