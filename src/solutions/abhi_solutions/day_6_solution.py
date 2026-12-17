from collections import defaultdict, deque


def calculate_eccentricity_from_v(source: int, adjacency_matrix: dict[list[int]]) -> int:
    queue = deque([(source, 0),])
    visited = {source: 0}
    while queue:
        node, num_hops_so_far = queue.popleft()
        neighbors = adjacency_matrix[node]
        for neighbor in neighbors:
            if neighbor not in visited:
                visited[neighbor] = num_hops_so_far + 1
                queue.append((neighbor, num_hops_so_far+1))
    return max(visited.values())


def get_distance(source: int, end: int, adjacency_matrix: dict[list[int]]):
    queue = deque([(source, 0),])
    visited = set()
    while queue:
        node, num_hops_so_far = queue.popleft()
        neighbors = adjacency_matrix[node]
        for neighbor in neighbors:
            if neighbor == end:
                return num_hops_so_far+1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, num_hops_so_far+1))
    return None


def bfs(adj, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def transforms(r, c):
    # All 8 symmetries of the square (rotations + reflections)
    return [
        ( r,  c), ( r, -c), (-r,  c), (-r, -c),
        ( c,  r), ( c, -r), (-c,  r), (-c, -r),
    ]

def solve_part2(adj, targets, target_id=2026):
# targets: {1: (x1, y1), 2: (x2, y2), 3: (x3, y3)}
    corners = [u for u, nbs in adj.items() if len(set(nbs)) == 2]
    c0 = corners[0]
    d0 = bfs(adj, c0)

    c1 = min(corners[1:], key=lambda u: d0[u])
    span = d0[c1]
    d1 = bfs(adj, c1)

    local: dict[int, tuple[int, int]] = {}
    for u in adj:
        r = (d0[u] + d1[u] - span) // 2
        c = d0[u] - r
        local[u] = (r, c)

    ids = list(targets)
    t0_opts = transforms(*local[ids[0]])
    tx0, ty0 = targets[ids[0]]

    for k in range(8):
        x0, y0 = t0_opts[k]
        dx, dy = tx0 - x0, ty0 - y0

        if all(
            (transforms(*local[i])[k][0] + dx, transforms(*local[i])[k][1] + dy)
            == targets[i]
            for i in ids
        ):
            rx, ry = transforms(*local[target_id])[k]
            return (rx + dx, ry + dy)

    raise ValueError("No symmetry matched the target coordinates")



def solution(lines):
    adjacency_matrix = defaultdict(list)
    for line in lines:
        edge = line.split("-")
        source = int(edge[0])
        sinks = [int(sink) for sink in edge[1].split(",")]
        adjacency_matrix[source] += sinks
        for sink in sinks:
            adjacency_matrix[sink].append(source)

    # The center is going to be the vertex that has the smallest worst case path to any other vertex
    vertex, min_seen_so_far = None, 100000
    for v in adjacency_matrix.keys():
        eccentricity = calculate_eccentricity_from_v(v, adjacency_matrix)
        if eccentricity < min_seen_so_far:
            vertex, min_seen_so_far = v, eccentricity
    print(f"vertex center is {vertex} with eccentricity {min_seen_so_far}")

    # Now we know the center. Let's orient the grid and find 2026
    a = solve_part2(adjacency_matrix, {1: (47,30), 2: (29,59), 3: (56,35)})
    print(a)

    
