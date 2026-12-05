class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}
        for i in range(len(strs)):
            key = tuple(sorted(strs[i]))
            if key not in hm:
                hm[key] = []
            hm[key].append(strs[i])
        res = []
        for i in hm:
            res.append(hm.get(i))
        return res