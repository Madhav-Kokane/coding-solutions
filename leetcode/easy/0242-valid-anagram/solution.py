class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        hashMap=dict()
        for i in s:
            hashMap[i]=hashMap.get(i,0)+1
        for i in t:
            if hashMap.get(i,0) > 0:
                hashMap[i] = hashMap[i]-1
            else:
                return False
        return True
