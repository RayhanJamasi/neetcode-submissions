class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        curr_len = 0
        max_len = 0
        chars = set()

        left = 0
        right = 0

        while right < len(s):
            if s[right] not in chars:
                curr_len += 1
                chars.add(s[right])
                right += 1
            
            else:
                chars.remove(s[left])
                left += 1
                curr_len -= 1

            max_len = max(curr_len, max_len)

        return max_len