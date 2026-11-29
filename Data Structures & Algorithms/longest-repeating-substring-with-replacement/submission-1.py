class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        unique_chars = set(s)

        total_max_count = 0;

        for char in unique_chars:

            left = 0
            right = 0
            max_count = 0
            char_count = 0
            not_char_count = 0

            while right < len(s):
                if s[right] == char:
                    char_count += 1
                    right += 1

                else:
                    if (not_char_count < k):
                        not_char_count += 1
                        right += 1
                    
                    else:
                        max_count = max(max_count, char_count + not_char_count)
                        if s[left] == char:
                            char_count -= 1
                        else:
                            not_char_count -= 1
                        left += 1

            max_count = max(max_count, char_count + not_char_count)

            total_max_count = max(total_max_count, max_count)

        return total_max_count



        