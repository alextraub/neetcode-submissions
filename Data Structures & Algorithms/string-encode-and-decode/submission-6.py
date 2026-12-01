class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''

        for s in strs:
            res += str(len(s)) + '#' + s
        
        return res

    def decode(self, s: str) -> List[str]:
        if not s: return []
        res = []

        i = 0
        while i < len(s):
            n = ''
            while s[i] != '#':
                n += s[i]
                i += 1
            n = int(n)
            i += 1
            res.append(s[i:i+n])
            i += n
        return res
