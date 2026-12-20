class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = {}

        for word in strs:
            new_word = sorted(word)
            result.setdefault("".join(new_word), []).append(word)

        return list(result.values())
        