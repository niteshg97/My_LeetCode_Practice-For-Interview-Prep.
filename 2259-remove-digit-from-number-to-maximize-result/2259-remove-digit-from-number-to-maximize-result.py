class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        last = -1
        n = len(number)
        for i in range(n):
            if number[i] == digit:
                last = i
                if i + 1 < n and number[i] < number[i + 1]:
                    return number[:i] + number[i + 1:]
        return number[:last] + number[last + 1:]
