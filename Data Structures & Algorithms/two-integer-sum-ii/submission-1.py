class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        x=[]
        first=0
        last=len(numbers)-1
        while(1):
            if numbers[first]+numbers[last]>target:
                last-=1
            elif numbers[first]+numbers[last]<target: 
                first+=1
            elif numbers[first]+numbers[last]==target:
                break
            else:
                return None
        x.append(first+1)
        x.append(last+1)
        return x






        

        