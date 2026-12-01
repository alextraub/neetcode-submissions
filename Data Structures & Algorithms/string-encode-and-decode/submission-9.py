class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs:
            output += f"{len(s)}#{s}"
        return output

    def decode(self, s: str) -> List[str]:
        output = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            output.append(s[j+1:j+length+1])
            i = j + length + 1

        return output
