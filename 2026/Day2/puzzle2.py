import math
def main():
    input = "input.txt"
    path = []
    with open(input, 'r') as file:
        for line in file: #stupid, there should only be one
            path = list(line.strip())
        #print(path)
    file.close() #do i need this?

    #waypoints = {"r": 0, "o": 1,"y": 2,"g": 3,"b": 4,"v": 5}
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    
    path = rearrange_path(path, waypoints)

    
    dist = 0
    for waypoint in path:
        value = get_index_of(waypoint, waypoints) #value of checkpoint
        pos = dist % len(waypoints)
        
        dist += get_steps(pos, value, waypoints)

    print(dist)





def get_index_of(waypoint: str, list: list) -> int:
    for i in range(len(list)):
        if list[i] == waypoint:
            return i
    return -1 #shouldnt happen


def get_steps(pos: int, value: int, waypoints: list) -> list:
    if pos > value:
        step = pos - value
        step = len(waypoints) - step
    elif pos < value:
        step = value - pos
    else:
        step = len(waypoints)
    return step
    


def rearrange_path(path: list, waypoints: list) -> list:
    rearranged = []
    for i in range(len(path)):
        if path[i] == "r":
            rearranged.append(path[i])
            path.pop(i)
            break
    
    

    while len(path) > 0:
        largest = 0
        largest_dist = -1
        found = False
        for i in range(len(path)):
            current_point = rearranged[len(rearranged)-1]
            if path[i] == current_point:
                rearranged.append(path.pop(i))
                found = True
                break
            dist = 0
            dist = get_steps(get_index_of(current_point, waypoints), get_index_of(path[i], waypoints), waypoints)
            
            if dist > largest_dist:
                largest = i
                largest_dist = dist
        
        if not found:
            rearranged.append(path.pop(largest))
            
        
        

    print(rearranged)
    return rearranged
            



















if __name__ == "__main__":
    main()