class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        if x < 70:
            adv = min(70 - x , t // fastRate)
            t -= adv * fastRate
            x += adv
        if x >= 70:
            adv = min(100 - x, t // slowRate)
            t -= adv * slowRate
            x += adv
        return x
