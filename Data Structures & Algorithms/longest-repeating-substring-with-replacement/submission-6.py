class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        low, high = 0, 0
        hm = {}
        maxFreq, maxLen = 0, 0
        while high < len(s):
            hm[s[high]] = hm.get(s[high], 0) + 1
            maxFreq = max(maxFreq, hm.get(s[high]))
            while high-low+1 - maxFreq > k:
                hm[s[low]] -= 1
                # if hm.get(s[low]) == 0:
                #     hm.remove(s[low])
                low += 1
            maxLen = max(maxLen, high-low+1)
            high += 1
        return maxLen
