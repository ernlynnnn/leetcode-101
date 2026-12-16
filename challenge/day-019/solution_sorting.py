class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        s1_len = len(s1)    # 2 
        target = sorted(s1)

        for i in range(len(s2)-s1_len+1): 
            window = s2[i : i + s1_len]
            if sorted(window) == target: 
                return True 
        return False
