from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        group=defaultdict(int)
        for i in nums:
            group[i]+=1
        return [key for key,values in sorted(group.items(),key=lambda x:x[1],reverse=True)[:k]]
            
        