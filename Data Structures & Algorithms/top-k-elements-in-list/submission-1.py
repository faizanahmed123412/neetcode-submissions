class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hmap = {}
        for num in nums:
            hmap[num] = hmap.get(num,0)+1
        l1 = sorted(hmap.keys(),key= lambda x : hmap[x],reverse = True)
        return l1[:k]   
        