import heapq
from collections import defaultdict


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
        elif count > top_3[0][0]:
            heapq.heapreplace(top_3, (count, id))
    print(f"largest 3 is: {top_3}")
    largest_product = top_3[0][1] * top_3[1][1] * top_3[2][1]
    print(f"largest product is: {largest_product}")

    # Pass 3 to use max heap to keep track of 3 least occuring ids
    bottom_3 = []
    for id, count in id_counter.items():
        if len(bottom_3) < 3:
            heapq.heappush_max(bottom_3, (count, id))
        elif count < bottom_3[0][0]:
            heapq.heapreplace_max(bottom_3, (count, id))
    print(f"smallest 3 is: {bottom_3}")
    smallest_product = bottom_3[0][1] * bottom_3[1][1] * bottom_3[2][1]
    print(f"smallest product is {smallest_product}")


    
    
