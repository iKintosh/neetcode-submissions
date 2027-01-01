class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:

        dict_count = {}

        for i in nums:
            if i in dict_count:
                dict_count[i] += 1
            else:
                dict_count[i] = 1

        def sort_function(x):
            return (dict_count[x], -x)

        return sorted(nums, key=sort_function)


        