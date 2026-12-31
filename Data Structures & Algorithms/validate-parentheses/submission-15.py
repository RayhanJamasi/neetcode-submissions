class Solution:
    def isValid(self, s: str) -> bool:

        mapping = {"[": "]",
                   "{": "}",
                   "(": ")"}

        opening = []

        if len(s) % 2 != 0:
            return False

        for char in s:
            if char in mapping:
                opening.append(char)

            else:
                if len(opening) == 0:
                    return False
                
                if mapping[opening.pop()] == char:
                    continue
                else:
                    return False

        if len(opening) != 0:
            return False
        return True

        