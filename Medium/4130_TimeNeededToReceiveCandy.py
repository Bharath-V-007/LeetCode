class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        bob = numChildren + 1
        time = 0
        while bob > 0:
            candies = 12
            candies -= min(numAdults,4)
            numAdults = max(0,numAdults - 4)
            bob -= candies
            if bob <= 0:
                return time
            time += 5
