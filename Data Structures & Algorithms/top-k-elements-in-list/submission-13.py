class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = Counter(nums)
        sorted_res = sorted(hm.items(), key = lambda item : item[1], reverse = True)
        res = []
        for (key, value) in sorted_res[:k]:
            res.append(key)
        return res
        
        