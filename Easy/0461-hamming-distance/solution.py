class Solution(object):
    def hammingDistance(self, x, y):
        z = x^y
        n = 0
        while z:
            n+= z&1
            z>>=1
        return n
        """
        :type x: int
        :type y: int
        :rtype: int
        """
        
