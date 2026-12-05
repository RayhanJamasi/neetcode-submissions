class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        unique_chars = set(s)

        total_max_count = 0

        for char in unique_chars:

            left = 0
            right = 0
            k_count = 0
            current_char_count = 0
            current_max_count = 0

            while right < len(s):
                
                #encountering the char im looking for
                if (s[right] == char):
                    right += 1
                    current_char_count += 1

                #finding diff char
                else:
                    #got space for k
                    if k_count < k:
                        k_count += 1
                        right += 1
                    #dont got space for k
                    else:
                        if s[left] == char:
                            current_char_count -= 1
                        else:
                            k_count -= 1
                        left += 1
                #updating max if needed
                if (current_char_count + k_count > current_max_count):
                    current_max_count = current_char_count + k_count

            if current_max_count > total_max_count:
                total_max_count = current_max_count

        return total_max_count

                    




        