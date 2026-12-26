class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        curr=1
        res=[1]*len(nums)
        i=1
        for i in range (1,len(nums)):
            res[i]=res[i-1]*nums[i-1]

        while i>=0:
            res[i]=curr*res[i]
            curr*=nums[i]
            i-=1
        return res

        
    