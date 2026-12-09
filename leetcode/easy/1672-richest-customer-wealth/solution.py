class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxWealth=float('-inf')
        

        for i in accounts:
            sum=0
            for j in i:
                sum+=j
            maxWealth=max(maxWealth,sum)
        return maxWealth

        