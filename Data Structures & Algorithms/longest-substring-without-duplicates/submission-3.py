class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        right = 0
        seen = set()
        curr_len = 0
        max_len = 0

        while right < len(s):

            if s[right] not in seen:
                seen.add(s[right])
                curr_len += 1
                right += 1

            else:
                max_len = max(curr_len, max_len)
                seen.remove(s[left])
                curr_len -= 1
                left += 1

        max_len = max(curr_len, max_len)
        return max_len