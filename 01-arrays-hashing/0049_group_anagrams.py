# Redo: yes

# Approach 1 :  nested loops. Time: O(n^2 * k log k)
class SolutionMine:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ans=[] 
        
        used_dict={}

        for word in strs :
            used_dict[word]=1
            
        for i in range(len(strs)) :
            if(used_dict[strs[i]]==0) :
                continue 
            curr=[strs[i]]
            for j in range(i+1,len(strs)) :
                if(len(strs[i])!=len(strs[j])) :
                    continue
                
                if(sorted(strs[i])==sorted(strs[j])) :
                    # used_dict[strs[i]]=0
                    used_dict[strs[j]]=0
                    curr.append(strs[j])
        
            ans.append(curr) 

        return ans


# Approach 2 :  dictionary by sorted word. Time: O(n * k log k), Space: O(n * k)
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        groups={} 

        for word in strs :
            key="".join(sorted(word)) 

            if(key not in groups) :
                groups[key]=[word] 
            else :
                groups[key].append(word) 

        return list(groups.values())
