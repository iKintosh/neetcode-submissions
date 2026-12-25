class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        n_h = [[i,j] for i, j in zip(names, heights)]
        sorted_names = [i[0] for i in sorted(n_h, key = lambda x: x[1], reverse=True)]
        return sorted_names
        