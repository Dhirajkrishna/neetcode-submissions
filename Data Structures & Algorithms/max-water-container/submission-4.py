class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left=0
        right=len(heights)-1
        maxi=0
        while left<right:
            x=(right-left)*min(heights[left],heights[right])
            maxi=max(maxi,x)
            if heights[right]>heights[left]:
                left+=1
            else:
                right-=1
        return maxi