class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = Counter(nums)
        sorted_res = sorted(hm.items(), key = lambda item : item[1], reverse = True)
        return [item[0] for item in sorted_res[:k]]
        
        