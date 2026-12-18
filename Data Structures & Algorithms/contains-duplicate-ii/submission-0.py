class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        dub_dict = {}

        for i, j in enumerate(nums):
            l = dub_dict.setdefault(j, [])
            if len(l) > 0 and (i - l[-1]) <= k:
                return True
            l.append(i)
            dub_dict[j] = l
        return False
            
        