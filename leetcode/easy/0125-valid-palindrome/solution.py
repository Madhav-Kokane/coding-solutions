class Solution:
    def check(self,i,j,s) -> bool:
        if i>=j:
            return True
        
        if i<j and not s[i].isalnum():
            return self.check(i+1,j,s)
        
        if i<j and not s[j].isalnum():
            return self.check(i,j-1,s)
        
        if i<j and s[i].lower() != s[j].lower():
            return False
        
        return self.check(i+1,j-1,s)

    
    def isPalindrome(self, s: str) -> bool:
        n=len(s)
        return self.check(0,n-1,s)
        