class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        seen = [False] * 101
        for num in bulbs:
            seen[num] ^= True
        result = [index for index in range(1,101) if seen[index]]
        return result
