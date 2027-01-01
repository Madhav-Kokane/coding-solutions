class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected=list(heights)
        expected.sort()
        cnt=0

        for i in range(0,len(heights)):
            if expected[i] != heights[i]:
                cnt=cnt+1
        return cnt
        