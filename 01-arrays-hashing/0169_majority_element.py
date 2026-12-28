# Time : O(n), Space: O(1)
# Redo: yes
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        el=nums[0] 
        count=1 

        for i in range(1,len(nums)) :
            if(count==0) :
                el=nums[i] 

            if(nums[i]!=el) :
                count-=1
            else:
                count+=1

        c=0
        for num in nums :
            if(num==el) :
                c+=1
        
        if(c>len(nums)/2) :
            return el 
        
        return -1


        