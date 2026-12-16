class Solution(object):
    def solve(self, board):
        rows, col = len(board), len(board[0])
        vis = [[0 for _ in range(col)] for _ in range(rows)]
        r,c = 0,0
        for c in range(col):
            if board[r][c] == "O" and vis[r][c] == 0:
                self.dfs(r, c, rows, col, vis, board)
        r,c = rows-1, 0
        for c in range(col):
            if board[r][c] == "O" and vis[r][c] == 0:
                self.dfs(r, c, rows, col, vis, board)
        r, c = 0, 0
        for r in range(rows):
            if board[r][c] == "O" and vis[r][c] == 0:
                self.dfs(r, c, rows, col, vis, board)
        r, c = 0, col-1
        for r in range(rows):
            if board[r][c] == "O" and vis[r][c] == 0:
                self.dfs(r, c, rows, col, vis, board)
        for r in range(rows):
            for c in range(col):
                if board[r][c] == "O" and vis[r][c] == 0:
                    board[r][c] = "X"
        
    def dfs(self, r, c, rows, col, vis, board):
        if r <0 or r>= rows or c<0 or c>= col:
            return
        if board[r][c] == "X":
            return
        if vis[r][c] == 1:
            return
        vis[r][c] = 1
        self.dfs(r-1, c, rows, col, vis, board)
        self.dfs(r, c-1, rows, col, vis, board)
        self.dfs(r+1, c, rows, col, vis, board)
        self.dfs(r, c+1, rows, col, vis, board)



        