class Solution(object):
    def defangIPaddr(self, address):
        ch=""
        for i in address:
            if i==".":
                ch+="["+i+"]"
            else:
                ch+=i
        return ch
        """
        :type address: str
        :rtype: str
        """
        
