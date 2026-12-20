from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # we could create 18 sets, and ensure that they are individually distinct
        # but this doesn't account for sub-boxes (groups of 9 box)
        # we could add 9 boxes on top of this existing setup?

        # just the initial search alone is going to be n^2, don't think we can do better than that...

        # create a list of 9 sets for each sub-grid, then check n^2 to ensure that:
        # each row is unique
        # each col is unique (will probably require sets again, for total of 18 sets)

        sub_grid_sets = defaultdict(set)
        column_sets = defaultdict(set)
        row_sets = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[0])):
                # check all the elts, if we find that an elt is either in the
                # current row set, it's col set, or it's sub_grid set, return false
                cur_elt = board[i][j]
                if cur_elt == ".":
                    continue

                subgrid_row, subgrid_col = i // 3, j // 3
                if cur_elt in sub_grid_sets[(subgrid_row, subgrid_col)] or cur_elt in column_sets[j] or cur_elt in row_sets[i]:
                    return False

                sub_grid_sets[(subgrid_row, subgrid_col)].add(cur_elt)
                row_sets[i].add(cur_elt)
                column_sets[j].add(cur_elt)

        return True


