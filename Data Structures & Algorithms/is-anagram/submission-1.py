class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        arr = [0]*26

        if len(s)!=len(t):
            return False

        for cs,ct in zip(s,t):

            idx_cs = ord(cs)-ord('a')
            idx_ct = ord(ct)-ord('a')

            arr[idx_cs]+=1
            arr[idx_ct]-=1

        for c in arr:
            if c!=0:
                return False
        return True