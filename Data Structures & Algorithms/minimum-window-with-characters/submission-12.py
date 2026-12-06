class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # base case
        if len(s) < len(t):
            return ""

        hm1, hm2 = {}, {}
        for i in range(len(t)):
            hm1[t[i]] = hm1.get(t[i], 0) + 1
        
        minLen = float('inf')
        required = len(hm1)
        target = 0
        startIdx = 0
        low, high = 0, 0
        
        while high < len(s):
            # populate first
            if s[high] in hm1:
                hm2[s[high]] = hm2.get(s[high], 0) + 1
                if hm1[s[high]] == hm2[s[high]]:
                    target += 1
                while target == required:
                    if high-low+1 < minLen:
                        minLen = high-low+1
                        startIdx = low
                    if s[low] in hm1:
                        hm2[s[low]] -= 1
                        if hm2[s[low]] < hm1[s[low]]:
                            target -= 1
                        if hm2[s[low]] == 0:
                            del hm2[s[low]]
                    low += 1
            high += 1
        if minLen == float('inf'):
            return ""
        return s[startIdx: startIdx+minLen]