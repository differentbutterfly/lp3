
## generates and counts all possible soltion but prints fisrt
def is_safe(board, row, col):
    # board[i] = column of the queen placed in row i
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve(board, row, n, result):
    if row == n:
        result[0] += 1
        if result[1] is None:
            result[1] = board[:]   # save only the first solution
        return
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1, n, result)
            board[row] = -1   # backtrack


def print_board(board, n):
    for i in range(n):
        line = ""
        for j in range(n):
            line += "Q " if board[i] == j else ". "
        print(line)


n = int(input("Enter N: "))
board = [-1] * n
result = [0, None]   # [total count, first solution]
solve(board, 0, n, result)

if result[0] == 0:
    print("No solution exists")
else:
    print("Total solutions:", result[0])
    print("\nOne solution:")
    print_board(result[1], n)


#======================================================================================================================
## generates and  prints for given col

def is_safe(board, row, col):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve(board, row, n):
    if row == n:
        return True                      # all queens placed
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            if solve(board, row + 1, n):
                return True              # stop at first solution
            board[row] = -1              # backtrack
    return False


def print_matrix(board, n):
    for i in range(n):
        line = ""
        for j in range(n):
            if board[i] == j:
                line += "1 "
            else:
                line += "0 "
        print(line)


n = int(input("Enter N: "))
first_col = int(input("Enter column (0 to N-1) of first queen in row 0: "))

if first_col < 0 or first_col >= n:
    print("Invalid column")
else:
    board = [-1] * n
    board[0] = first_col                 # first queen is pre-placed

    if solve(board, 1, n):               # backtracking starts from row 1
        print("\nFinal N-Queens matrix:")
        print_matrix(board, n)
    else:
        print("No solution with the first queen at this position")


#========================================================================================================================
# exact solution but more tirvial

def is_safe(board, row, col):
    n = len(board)

    # same column (rows above)
    for i in range(row):
        if board[i] == col:
            return False

    # upper-left diagonal
    i = row - 1
    j = col - 1
    while i >= 0 and j >= 0:         # FIX: was `or`
        if board[i] == j:
            return False
        i -= 1
        j -= 1

    # upper-right diagonal
    i = row - 1
    j = col + 1
    while i >= 0 and j < n:          # FIX: was `or`
        if board[i] == j:
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, n):
    if row == n:
        return True
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col
            if solve(board, row + 1, n):
                return True
            board[row] = -1
    return False                     # FIX: was missing


def print_board(board, n):
    for i in range(n):
        line = ""
        for j in range(n):
            if board[i] == j:
                line += "1 "
            else:
                line += "0 "         # FIX: 0 instead of "." for a matrix
        print(line)


def main():
    n = int(input("Enter N: "))
    first_col = int(input("Enter column of first queen (0 to N-1): "))

    if first_col < 0 or first_col >= n:
        print("invalid col number")
    else:
        board = [-1] * n             # FIX: was [1] * n
        board[0] = first_col

        if solve(board, 1, n):
            print(f"solution for {n} queen board:")
            print_board(board, n)
        else:
            print(f"no solution for {n} queen board with queen at {first_col}")


if __name__ == "__main__":
    main()

# get the first sol

# def main():
#     n = int(input("Enter N: "))

#     board = [-1] * n

#     if solve(board, 0, n):
#         print(f"first solution for {n} queen board:")
#         print_board(board, n)
#     else:
#         print(f"no solution for {n} queen board")


# if __name__ == "__main__":
#     main()