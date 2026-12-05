class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for i in range(len(strs)):
            res.append(strs[i] + chr(257))
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        temp = []
        for i in range(len(s)):
            if s[i] != chr(257):
                temp.append(s[i])
            else:
                res.append(''.join(temp))
                temp = []
        return res