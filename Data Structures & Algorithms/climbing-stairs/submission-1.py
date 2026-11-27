class Solution:
    def climbStairs(self, n: int) -> int:
        stairs = [i+1 for i in range(n)]
        solution_list = []
        for i, stair_number in enumerate(stairs):
            if stair_number == 1:
                solution_list.append(1)
            elif stair_number == 2:
                solution_list.append(2)
            else:
                solution_list.append(solution_list[i-1] + solution_list[i-2])
        return solution_list[-1]

    # n == 5
    #     n == 4
    #      -> n == 3
    #       -> n = 1
    #       -> n = 2
    #      -> n == 2
    #     -> n == 3
    #       -> n = 1
    #       -> n = 2