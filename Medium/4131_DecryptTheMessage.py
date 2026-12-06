class Solution:
    def decryptMessage(self, s: str) -> str:
        message = []
        token = []
        num = 0
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == ' ':
                token.append(num)
                num = 0
        token.append(num)
        i = 0
        string = []
        for ch in s:
            if ch.isalpha():
                asci = ord(ch) - 97
                asci -= token[i] % 26
                if asci < 0:
                    asci += 26
                string.append(chr(asci + 97))
            elif ch == '#':
                message.append(''.join(string))
                string = []
                i += 1
        return ' '.join(message)
