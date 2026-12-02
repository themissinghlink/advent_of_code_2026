from collections import defaultdict

import heapq

def solution(lines):
    id_counter = defaultdict(int)
    top_3 = []
    # Pass 1 to keep track of id counts
    for line in lines:
        id = int(line)
        id_counter[id] += 1
    # Pass 2 to use min heap to keep track of top 3 most occuring ids.
    for id, count in id_counter.items():
        if len(top_3) < 3:
            heapq.heappush(top_3, (count, id))
        elif id_counter[id] > top_3[0][0]:
            heapq.heapreplace(top_3, (count, id))
    print(f"largest 3 is: {top_3}")
    output = top_3[0][1] * top_3[1][1] * top_3[2][1]
    print(output)

    
    
