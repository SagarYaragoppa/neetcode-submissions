class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        max_area = 0
        while left < right :
            width = right - left
            if height[right]>height[left]:
                height_value= height[left]
                area = width * height_value
                if area > max_area:
                    max_area = area
                left = left +1
            else:
                height_value = height[right]
                area = width * height_value
                if area > max_area:
                    max_area = area
                right = right-1
        return max_area