class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        sudoku board
        vaid if:
            row contains 1-9 all digits, w/o dup
            column same thing
            each square same thing

        #1 check every row
        #2 check every column
        #3 check every box

        empty is given by "."

        Method:
        have a hashset, contains all seen. (for every row, new hashset)
        check against hashset, and if seen we flag false immediately.

        Do the same for the columns

        now for boxes. 
        1 2 3
        4 5 6
        7 8 9

        0: 0 1 2 3 4 5 6 7 8
        1: 0 1 2 3 4 5 6 7 8
        2: 0 1 2 3 4 5 6 7 8
        3: 0 1 2 3 4 5 6 7 8
        ...                 
                            ro = 0
                            while ro < num rows total:
        alway in groups of 3 --> range(ro, ro+3) -->lets say right now its 0,1,2 where ro=0
                                    co = 0
                                    while co < len(row):
                                        range(co, co+3) --> needs to repeat for all sets of 3.
                                        co += 3
                                    --> co = 0 [0,1,2] --> co=3 [3,4,5] --> co= 6[6,7,8]
                                    ro += 3
        """


        #check all rows first
        num_rows = len(board)
        num_cols = len(board[0])

        for row in range(num_rows):
            seen = set()
            for row_element in board[row]:
                if row_element == ".":
                    continue

                if row_element in seen:
                    return False
                seen.add(row_element)

        for col in range(num_cols):
            seen = set()
            for row in range(num_rows):
                if board[row][col] == ".":
                    continue

                if board[row][col] in seen:
                    return False
                seen.add(board[row][col])

        
        #now, check each box
        ro = 0
        co = 0
        while ro < num_rows+1 and co < num_cols:
            
            seen = set()
            for row_index in range(ro, ro + 3):
                for column_index in range(co, co+3):
                    if board[row_index][column_index] == ".":
                        continue

                    if board[row_index][column_index] in seen:
                        return False
                    seen.add(board[row_index][column_index])
            
            ro += 3
            
            if ro == num_rows:
                co += 3
                ro = 0

        return True


    """
    Time Complexity: O(n*m)
    Space: O(n + m). But because n, m are the same, it can be O(n) or O(m) either results in the same time complexity.
    """











        