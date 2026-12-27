# Idea: keep a set of numbers already seen
# Time: O(n), Space: O(n)
# Redo: no

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen=set() 

        for i in nums :
            if i in seen :
                return True

            seen.add(i) 

        return False

        # or return len(nums)>len(set(nums))
