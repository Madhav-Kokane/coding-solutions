class Solution:
    def reverseWords(self, s: str) -> str:
        s=s.strip()
        
        new_list=s.split()
        new_list.reverse()

        result=" ".join(new_list)
        result.lstrip()
        return result