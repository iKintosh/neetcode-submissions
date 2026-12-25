class Solution:
    def firstUniqChar(self, s: str) -> int:
        for i, symbol in enumerate(s):
            if symbol not in (s[:i] + s[i+1:]):
                return i
        return -1
        