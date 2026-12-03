def main():
    input = "input.txt"
    
    grid: list[list[str]] = []
    with open(input, 'r') as file:
        for line in file:
            squares: list[str] = list(line.strip())
            grid.append(squares)

    for line in grid:    
        print(line)

    found_squares: int = 0
    for curr_y in range(len(grid) ):
        for curr_x in range(len(grid)-1):
            #max_left = curr_x
            max_offset: int = min((len(grid[0]) -1) - curr_x , (len(grid) -1 - curr_y))

            while max_offset > 0: #gradually decrease square size
                curr: tuple[int,int] = (curr_y, curr_x)
                down: tuple[int,int] = (curr_y + max_offset ,curr_x)
                right: tuple[int,int] = (curr_y, curr_x + max_offset)
                diagonal: tuple[int,int] = (curr_y + max_offset, curr_x + max_offset)
                if check_for_square(grid, curr, down, right, diagonal):
                    found_squares += 1
                    #print(curr_x, ":", curr_y, ": squares:", found_squares)

                max_offset -= 1
    print(f"Squares: {found_squares}")

        

def check_for_square(grid: list[list[str]], curr: tuple[int,int], down: tuple[int,int], right: tuple[int,int], diagonal: tuple[int,int])-> bool:
    positions: list[tuple[int,int]] = [curr, down, right, diagonal]
    is_square = True
    for position in positions:
        if not grid[position[0]][position[1]] == "#":
            is_square = False
            break
    
    return is_square

if __name__ == "__main__":
    main()
        