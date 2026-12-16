class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=[]
        for i in range(len(nums)-1):
            r=i+1
            z=len(nums)-1
            while r<z:
                if nums[i]+nums[r]+nums[z]==0:
                    s=[nums[i],nums[r],nums[z]]
                    s.sort()
                    if s not in result:
                        result.append(s)
                    z-=1
                    r+=1
                elif nums[i]+nums[r]+nums[z]> 0:
                    z-=1
                else:
                    r+=1
        return result


