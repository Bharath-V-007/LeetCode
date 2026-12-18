class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        operators = {'+','-','*','/'}
        for i in range(len(tokens)):
            if tokens[i] in operators:
                op2 = stack.pop()
                op1 = stack.pop()
                oper = tokens[i]
                if oper == '+':
                    ans = op1 + op2
                elif oper == '-':
                    ans = op1 - op2
                elif oper == '*':
                    ans = op1 * op2
                elif oper == '/':
                    ans = abs(op1) // abs(op2)
                    if (op1 < 0) != (op2 < 0):
                        ans = -ans
                stack.append(ans)
            else:
                stack.append(int(tokens[i]))
        return stack.pop()
