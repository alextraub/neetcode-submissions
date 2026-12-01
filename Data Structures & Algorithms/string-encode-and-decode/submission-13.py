class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([f"{len(s)}#{s}" for s in strs])

    def decode(self, s: str) -> List[str]:
        res = []

        i = 0
        while i < len(s):
            j = i + 1
            while s[j] != '#':
                j += 1
            l = int(s[i:j])
            res.append(s[j+1:j+l+1])
            i = j + l + 1
            



        return res