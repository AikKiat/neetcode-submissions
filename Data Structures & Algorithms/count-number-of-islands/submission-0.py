class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Whenever we see a '1', we try to expand and find out more '1's and this expands to find the island.
        Hence this is a BFD approach that expands by breadth, and when the BFS recursion ends then we know that we have found just 1 island. We set all these touched coordinates to be explored (keep an explored set) so that we dont double count / consider these nodes again. Therefore, whenever we meet a new '1' in the unexplored set, this is a new island that can be potentiall explored and fully discovered. Increment result hence, which indicates the number of islands.
        """

        ROWS = len(grid)
        COLS = len(grid[0])

        explored = set()

        def bfs_traversal(queue):

            while len(queue) > 0:
                r,c = queue.pop(0)

                explored.add((r,c))

                directions = [(1,0),(-1,0),(0,-1),(0,1)]

                #Get all traversable coordinates from this current point, to expand our island.
                for direction in directions:
                    r_new, c_new = r + direction[0], c + direction[1]
                    if r_new < 0 or r_new >= ROWS or c_new < 0 or c_new >= COLS:
                        continue #invalid coord.

                    if grid[r_new][c_new] == "1" and (r_new, c_new) not in explored:
                        queue.append((r_new, c_new))

                    explored.add((r_new,c_new))

        result = 0
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in explored:
                    continue
                
                if grid[r][c] == "1":
                    result += 1
                    #expand the island now.
                    bfs_traversal([(r,c)])

        return result

                

                

