class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n=len(nums)
        ans=nums.copy()
        for i in range(n) :
            ans.insert(i+n,ans[i])

        return ans

    # or start a loop and append the current element 
    # or return nums+nums

        