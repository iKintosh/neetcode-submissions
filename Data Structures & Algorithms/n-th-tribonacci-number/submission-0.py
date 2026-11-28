class Solution:
    def tribonacci(self, n: int) -> int:
        sequence = [0, 1, 1]
        if n < 3:
            return sequence[n]
        else: 
            for i in range(3, n+1):
                sequence.append(sequence[i-3] + sequence[i-2] + sequence[i-1])
            return sequence[-1]
        