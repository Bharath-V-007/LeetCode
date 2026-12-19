class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        string = ''
        for i in range(len(words)):
            string += words[i]
            if s == string:
                return True
            elif len(string) >= len(s):
                break
        return False
