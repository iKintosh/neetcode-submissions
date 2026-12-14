class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        result = [max(arr[i:]) for i in range(1, len(arr))]
        result.append(-1)
        return result

        