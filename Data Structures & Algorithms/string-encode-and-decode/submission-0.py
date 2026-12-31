class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            result += str(len(s)) + "#" + s

        return result

    def decode(self, s: str) -> List[str]:
        result = []

        i=0
        while i<len(s):
            split_char = s.find("#", i)
            s_len = int(s[i:split_char])
            start = split_char+1
            end = start+s_len

            result.append(s[start:end])
            
            i = end

        return result
