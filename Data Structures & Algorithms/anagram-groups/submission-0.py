from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups=defaultdict(list)
        for x in strs:
            c="".join(sorted(x))
            groups[c].append(x)
        return list(groups.values())
        
        
        


        
        