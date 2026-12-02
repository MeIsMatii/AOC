import math
def main():
    input = "Day2\\input.txt"
    path = []
    with open(input, 'r') as file:
        for line in file: #stupid, there should only be one
            path = list(line)
        #print(path)
    file.close() #do i need this?

    #waypoints = {"r": 0, "o": 1,"y": 2,"g": 3,"b": 4,"v": 5}
    waypointsList = ['r', 'o', 'y', 'g', 'b', 'v']
    
    dist = 0
    for waypoint in path:
        value = get_index_of(waypoint, waypointsList) #value of checkpoint
        pos = dist % len(waypointsList)
        
        if pos > value:
            step = pos - value
            step = len(waypointsList) - step
        elif pos < value:
            step = value - pos
        else:
            step = len(waypointsList)
        
        dist += step


    print(dist)




def get_index_of(waypoint: str, list: list) -> int:
    for i in range(len(list)):
        if list[i] == waypoint:
            return i
    return -1 #shouldnt happen
    



























if __name__ == "__main__":
    main()