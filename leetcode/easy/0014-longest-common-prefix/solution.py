class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix=strs[0]

        n=len(strs)
        for i in range(1,n):
            j=0
            current_str=strs[i]
 
            while j<len(prefix) and j<len(current_str) and prefix[j] == current_str[j]:
                j=j+1
            
            prefix="".join(current_str[:j])

            if prefix == "":
                return ""
        return prefix
        