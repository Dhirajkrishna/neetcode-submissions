class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        seen=set()
        maxi=0
        for i in range(len(s)):
            while s[i] in seen:
                seen.remove(s[left])
                left+=1
            length=i-left+1
            seen.add(s[i])

            maxi=max(maxi,length)
        return maxi

