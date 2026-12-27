class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        shortest_str=min(strs,key=len) 
        ans=""

        start=0
        while(start<len(shortest_str)):
            for word in strs :
                if(word[start])!=shortest_str[start] :
                    return ans
            ans+=shortest_str[start] 
            start+=1

        return ans