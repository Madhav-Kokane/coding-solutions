class Solution:
    def firstUniqChar(self, s: str) -> int:
        hash_set={}
        for i in range(0,len(s)):
            hash_set[s[i]]=hash_set.get(s[i],0)+1

        for i in range(0,len(s)):
            if  hash_set.get(s[i]) == 1:
                return i
        return -1
        