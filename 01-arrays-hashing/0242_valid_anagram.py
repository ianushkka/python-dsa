# The imposter is either a letter not in s, or an extra copy of one that is.
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s)!=len(t)) :
            return False
        
        dict_s={} 

        for ch in s :
            if(ch in dict_s): 
                dict_s[ch]+=1
            else :
                dict_s[ch]=1
        
        for ch in t :
            if ch not in dict_s or dict_s[ch]==0 :
                return False 
            
            dict_s[ch]-=1
        
        for ch in dict_s :
            if(dict_s[ch]!=0):
                return False
        
        return True
            
        # OR REMOVE THE THIRD LOOP - 
            # because this entire logic only runs when the lengths of both strings are equal.
            # third loop checks if an element in dict_s is left without a partner in t.
            # But thats not needed cause - (in False case where matching fails) the s and t are of equal length, hence in t there must be another element (imposter) which isnt matching in dict_s.
            # Because THIS IS ALREADY CAUGHT BY if ch not in dict_s or dict_s[ch]==0 : return False . 
            # HENCE no need for third loop.
            # The imposter is either a letter not in s, or an extra copy of one that is.

        # OR - use collections.Counter() to count the frequency of each character in both strings and compare the two counters. If they are equal, then the strings are anagrams of each other. This approach is more concise and efficient.

