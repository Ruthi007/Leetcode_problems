class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        closest=nums[0]+nums[1]+nums[2]    #should be a sum of three values not one
        for i, a in enumerate(nums):
            l,r=i+1,len(nums)-1
            while l<r:
                total=a+nums[l]+nums[r]
                if total==target:
                    return total
                if abs(total-target)<abs(closest-target):
                    closest=total
                if total>target:
                    r-=1
                else:
                    l+=1    
        return closest