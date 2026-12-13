class Solution:
    def replaceDigits(self, s: str) -> str:
        string = list(s)
        n = len(string)
        i = 0
        while i+1 < n:
            ch = string[i]
            num = string[i+1]
            string[i+1] = chr(ord(ch) + int(num))
            i += 2
        return ''.join(string)
