class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        hm1, hm2 = {}, {}
        for i in range(len(s1)):
            hm1[s1[i]] = hm1.get(s1[i], 0) + 1
        
        low, high = 0, 0
        while high < len(s2):
            if s2[high] in hm1:
                hm2[s2[high]] = hm2.get(s2[high], 0) + 1
                while high-low+1 > len(s1):
                    if s2[low] in hm1:
                        hm2[s2[low]] -= 1
                        if hm2[s2[low]] == 0:
                            del hm2[s2[low]]
                    low += 1
                if high-low+1 == len(s1) and hm1 == hm2:
                    return True
            high += 1
        return False