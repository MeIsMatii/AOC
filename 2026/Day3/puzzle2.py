def main():
    input = "test.txt"
    
    grid: list[list[str]] = []
    with open(input, 'r') as file:
        for line in file:
            squares: list[str] = list(line.strip())
            grid.append(squares)

    for line in grid:    
        print(line)

    found_squares: set[tuple[int,int]] = set()
    for curr_y in range(len(grid) ):
        for curr_x in range(len(grid)):
            #max_left = curr_x
            max_offset: int = min((len(grid[0]) -1) - curr_x , (len(grid) -1 - curr_y))

            while max_offset > 0: #gradually decrease square size # could use for but this looks prettier :3
                curr: tuple[int,int] = (curr_y, curr_x)
                down: tuple[int,int] = (curr_y + max_offset ,curr_x)
                right: tuple[int,int] = (curr_y, curr_x + max_offset)
                diagonal: tuple[int,int] = (curr_y + max_offset, curr_x + max_offset)
                
                found_squares.update(check_for_square_rot(grid, curr, down, right, diagonal, max_offset))
                max_offset -= 1
    print(f"Squares: {found_squares}")

        
def check_for_square_rot(grid: list[list[str]], curr: tuple[int,int], down: tuple[int,int], right: tuple[int,int], diagonal: tuple[int,int], offset: int)-> set[tuple[int,int]]:
    max_rotations: int = min(len(grid) - 1 - curr[0],len(grid[0]) - 1 - curr[1])

    found_rot_squares: set[tuple[int,int]] = set()
    for rotation_offset in range((max_rotations // 2) + 1):
        rot_curr = (curr[0], curr[1] + rotation_offset)
        rot_right = (curr[0] + rotation_offset, curr[1])
        rot_down = (curr[0] - rotation_offset, curr[1])
        rot_diagonal = (curr[0], curr[1] - rotation_offset)
        if check_for_square(grid, rot_curr, rot_down, rot_right, rot_diagonal):
            found_rot_squares.add(tuple(sorted([rot_curr, rot_down, rot_right, rot_diagonal])))
    
    return found_rot_squares

def check_for_square(grid: list[list[str]], curr: tuple[int,int], down: tuple[int,int], right: tuple[int,int], diagonal: tuple[int,int])-> bool:
    positions: list[tuple[int,int]] = [curr, down, right, diagonal]
    is_square = True
    for position in positions:
        if not (0 <= position[0] < len(grid) and 0 <= position[1] < len(grid[0])):
            is_square = False
            break
        elif not grid[position[0]][position[1]] == "#":
            is_square = False
            break
    
    return is_square

if __name__ == "__main__":
    main()
        