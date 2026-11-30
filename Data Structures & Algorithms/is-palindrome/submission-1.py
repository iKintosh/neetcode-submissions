class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = ''.join(filter(str.isalnum, s))
        str_len = len(s)
        for i in range(str_len):
            if s[i] != s[str_len-1-i]:
                return False
        return True