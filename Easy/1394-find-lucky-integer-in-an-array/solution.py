class Solution(object):
    def findLucky(self, arr):
        d = {}
        for i in arr:
            d[i] = d.get(i,0)+1
        #a = max(d.values())
        a = []
        for i in d:
            if d[i] == i:
                a.append(i)
        if a:
            return max(a)
        return -1
        """
        :type arr: List[int]
        :rtype: int
        """
        
