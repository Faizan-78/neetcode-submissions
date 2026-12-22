class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        maxArea = 0

        for i in range(len(heights) + 1):
            h = heights[i] if i < len(heights) else 0

            while st and h < heights[st[-1]]:
                idx = st.pop()
                pse = st[-1] if st else -1
                nse = i
                width = nse - pse - 1
                area = heights[idx] * width
                maxArea = max(area,maxArea)

            if i < len(heights):
                st.append(i)

        return maxArea