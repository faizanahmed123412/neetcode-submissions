class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      hmap1 , hmap2 = {} , {}
      if len(s) != len(t) :
        return False
      else :
        for value in range(len(s)):
          hmap1[s[value]] = 1 + hmap1.get(s[value],0)
          hmap2[t[value]] = 1 + hmap2.get(t[value],0)
        if hmap1 == hmap2 :
          return True  
        else :
          return False  




        