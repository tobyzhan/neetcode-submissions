class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dct = {}

        for x in s:
            if x not in dct:
                dct[x] = 1
            
            else:
                dct[x] += 1
        
        tdct = {}

        for y in t:
            if y not in tdct:
                tdct[y] = 1
            
            else:
                tdct[y] += 1
        
        return dct == tdct