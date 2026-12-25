class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        note_dict = {i: ransomNote.count(i) for i in set(ransomNote)}
        magazine_dict = {i: magazine.count(i) for i in set(magazine)}
        print(note_dict, magazine_dict)
        for k, v in note_dict.items():
            if k not in magazine_dict or magazine_dict[k] < v:
                return False
        return True
        