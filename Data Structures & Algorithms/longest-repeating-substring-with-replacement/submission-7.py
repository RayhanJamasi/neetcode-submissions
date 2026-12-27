class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        letters = set(s)
        max_len = 0

        for char in letters:

            left = 0
            right = 0
            k_count = 0
            curr_max_len = 0

            while right < len(s):
                if s[right] == char:
                    right += 1
                
                else:
                    if k_count < k:
                        k_count += 1
                        right += 1
                    
                    else:
                        if s[left] != char: k_count -= 1
                        left += 1

                curr_max_len = max(right - left, curr_max_len)

            max_len = max(curr_max_len, max_len)

        return max_len