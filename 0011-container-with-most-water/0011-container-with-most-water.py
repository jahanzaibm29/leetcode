class Solution:
    def maxArea(self, height: list[int]) -> int:
        start=0
        end=len(height)-1
        maxArea=0
        while start < end:
            area = min(height[start],height[end])* (end+ - start)
            # print("min : ",min(height[start],height[end]))
            # print("range : ",(end+1) - start)
            if area > maxArea:
                maxArea = area
            if height[start]< height[end]:
                start+=1
            else:
                end-=1
        return maxArea