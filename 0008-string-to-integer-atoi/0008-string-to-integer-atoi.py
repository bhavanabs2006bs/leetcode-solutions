
class Solution:
    def myAtoi(self, s: str) -> int:
        i = 0
        n = len(s)
        while i < n and s[i] == ' ':
            i += 1
        sign = 1

        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1
        num = 0
        while i < n and s[i].isdigit():
            digit = int(s[i])
            num = num * 10 + digit
            i += 1
        num = num * sign
        INT_MIN = -(2 ** 31)
        INT_MAX = (2 ** 31) - 1
        num = max(INT_MIN, min(num, INT_MAX))
        return num

        