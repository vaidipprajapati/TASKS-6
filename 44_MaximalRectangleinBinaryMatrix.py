def largestRectangleArea(heights):
    stack, max_area = [], 0
    heights.append(0)
    for i, h in enumerate(heights):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    heights.pop()
    return max_area

def maximalRectangle(matrix):
    if not matrix:
        return 0
    n = len(matrix[0])
    heights = [0] * n
    max_area = 0
    for row in matrix:
        for i in range(n):
            heights[i] = heights[i] + 1 if row[i] == 1 else 0
        max_area = max(max_area, largestRectangleArea(heights))
    return max_area

# User input
r, c = map(int, input("Enter rows and columns: ").split())
matrix = []
print("Enter matrix row by row (0/1 values):")
for _ in range(r):
    row = list(map(int, input().split()))
    matrix.append(row)

print("Maximal Rectangle Area:", maximalRectangle(matrix))
