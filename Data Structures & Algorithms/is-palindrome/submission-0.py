class Solution:
    def is_alphanumeric(self,char):
        is_lower = 'a' <= char <= 'z'
        is_upper = 'A' <= char <= 'Z'
        is_digit = '0' <= char <= '9'
        
        if not (is_lower or is_upper or is_digit):
            return False       
        return True

    def isPalindrome(self, s: str) -> bool:
        i =0
        j = len(s)-1

        while(i<j):
            while i<j and not self.is_alphanumeric(s[i]) :
                i+=1
            while i<j and not self.is_alphanumeric(s[j]):
                j-=1
            if(s[i].lower()!=s[j].lower()):
                return False
            i+=1
            j-=1
        
        return True


        