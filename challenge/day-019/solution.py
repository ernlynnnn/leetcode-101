class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        m = len(s1)

        if m > len(s2): 
            return False 

        need = [0] * 26 
        have = [0] * 26 

        for ch in s1: 
            # turns a letter into a list pos 
            need[ord(ch) - ord('a')] += 1 
        
        for ch in s2[:m]: 
            have[ord(ch) - ord('a')] += 1
        if have == need: 
            return True 
        
        for i in range(m, len(s2)): 
            have[ord(s2[i])- ord('a')] += 1 
            have[ord(s2[i-m]) - ord('a')] -= 1
            if have == need: 
                return True 
        return False
