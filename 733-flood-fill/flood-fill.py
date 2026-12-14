class Solution(object):
    def floodFill(self, image, sr, sc, color):
        m, n = len(image), len(image[0])
        initial = image[sr][sc]

        if initial == color:
            return image

        q = deque([(sr, sc)])
        image[sr][sc] = color

        while q:
            i, j = q.popleft()

            for dx, dy in [(0,1), (1,0), (-1,0), (0,-1)]:
                ni, nj = i + dx, j + dy

                if 0 <= ni < m and 0 <= nj < n:
                    if image[ni][nj] == initial:
                        image[ni][nj] = color
                        q.append((ni, nj))

        return image

        