class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count =0
        cand =0
        for i in range(len(nums)):
            if(count ==0):
                nums[i] == cand
            if(nums[i]==cand):
                count+=1
            else:
                count-=1
        return nums[i]