class Solution:
    def isValid(self, s: str) -> bool:

        stack = []
        s = list(s)
        pairs = {
        "(": ")",
        "[": "]",
        "{": "}"
        }

        if len(s) % 2 != 0:
            return False

        for i in range(len(s)):
            if s[i] in pairs:
                stack.append(s[i])
            elif stack:
                if s[i] == pairs[stack[-1]]:
                    stack.pop()
                else:
                    return False
            else:
                return False

        if (not stack):
            return True
        return False
                


        