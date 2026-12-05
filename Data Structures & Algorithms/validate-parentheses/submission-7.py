class Solution:
    def isValid(self, s: str) -> bool:

        s = list(s)
        
        pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
        }

        i = 0

        if len(s) % 2 != 0:
            return False

        while len(s) != 0:
            if (s[i] in pairs):

                if i == 0:
                    return False
                else:
                    if (s[i - 1] == pairs[s[i]]):
                        del s[i]
                        del s[i - 1]
                        
                        if (i - 1 >= len(s)):
                            i -= 2
                        else:
                            i -= 1
                    else:
                        return False

            else:
                if (i == len(s) - 1):
                    return False
                i += 1

        return True
        
        

        