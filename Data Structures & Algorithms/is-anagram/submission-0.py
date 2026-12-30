class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = 0
        for letter in t:
            if letter in s:
                s = s.replace(letter, "", 1)
                # print(s)
                count += 1
        
        return (count == len(t) and s == "")