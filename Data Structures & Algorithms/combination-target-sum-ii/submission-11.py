class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        hs = set()
        temp = []
        total = 0
        start = 0
        self.backtrack(candidates, target, hs, temp, total, start)
        return [list(t) for t in hs]

    def backtrack(self, candidates, target, hs, temp, total, start):
        #base case
        if total == target:
            hs.add(tuple(temp))
            return
            
        if start == len(candidates):
            return
        
        
        if total > target:
            return
        
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i-1]:
                continue
            temp.append(candidates[i])
            total += candidates[i]
            self.backtrack(candidates, target, hs, temp, total, i+1)
            total -= candidates[i]
            temp.pop()
        