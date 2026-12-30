class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        seen = {}
        for ch in arr:
            seen[ch] = seen.get(ch,0) + 1
        for key,val in seen.items():
            if val == 1:
                k -= 1
                if k == 0:
                    return key
        return ''
