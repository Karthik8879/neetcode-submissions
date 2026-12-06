class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hs = set()
        maxLen = 0
        left = 0
        right = 0

        while right < len(s):
            while s[right] in hs:
                hs.remove(s[left])
                left += 1
            hs.add(s[right])
            maxLen = max(maxLen, len(hs))
            right += 1
        return maxLen