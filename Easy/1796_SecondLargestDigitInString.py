class Solution:
    def secondHighest(self, s: str) -> int:
        large , result = -1 , -1
        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > large:
                    large , result = num , large
                elif num > result and num != large:
                    result = num
        return result
