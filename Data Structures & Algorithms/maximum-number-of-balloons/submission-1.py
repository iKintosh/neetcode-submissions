class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        required_letter_dict = {i: text.count(i) for i in "balloon"}
        required_letter_dict["l"] //= 2
        required_letter_dict["o"] //= 2
        result = 10_000 
        for k, v in required_letter_dict.items():
            if v < result:
                result = v
        return result