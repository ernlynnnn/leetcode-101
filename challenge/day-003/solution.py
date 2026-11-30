# Day 3 - 49. Group Anagrams (sorted-string key + list lookups, O(n·(k log k + g·k)) time, O(n·k) space)
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        arr = [] 
        group = [] 
        temp = []

        for string in strs: 
            sorted_str = "".join(sorted(string))
            if sorted_str not in group: 
                group.append(sorted_str)
            idx = group.index(sorted_str)
            temp.append(group.index(sorted_str))

        arr = [[] for _ in range(len(group))]
        for i, string in enumerate(strs): 
            arr[temp[i]].append(string)
        return arr
