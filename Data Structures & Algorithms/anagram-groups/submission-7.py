class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        result = {}

        for word in strs:
            result.setdefault("".join(sorted(word)), []).append(word)

        string = []

        for value in result.values():
            string.append(value)

        return string