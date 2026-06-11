class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = []
        hmap = collections.defaultdict(list)
        for s in strs:
            sorted_string = "".join(sorted(s))
            hmap[sorted_string].append(s)
        result = list(hmap.values())
        return result