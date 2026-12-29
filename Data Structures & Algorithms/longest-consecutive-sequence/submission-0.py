class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxCurr=0
        set_nums = set(nums)


        for num in set_nums:
            if num-1 not in  set_nums:
                counter=0
                curr=num
                while curr in set_nums:
                    counter+=1
                    curr+=1
                maxCurr= max(maxCurr,counter)
        return maxCurr
        