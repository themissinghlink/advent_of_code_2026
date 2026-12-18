from dataclasses import dataclass
from typing import Self
from collections import defaultdict


@dataclass
class Node:
    name: str


@dataclass
class LeafNode(Node):
    x: int
    y: int

    @classmethod
    def from_at_statement(cls, statement: str) -> tuple[int, int, str]:
        raw_statement = statement.split(" is at ")
        name = raw_statement[0].replace(" ", "")
        coordinates = raw_statement[1].split(",")
        x = coordinates[0].replace(" ", "")
        y = coordinates[1].replace(" ", "")
        return cls(name, int(x), int(y))


@dataclass
class SingleNode(Node):
    dx: int
    dy: int
    child: str

    @classmethod
    def from_distance_statement(cls, statement: str) -> tuple[str, int, int, str]:
        raw = statement.split(" is ")
        name = raw[0].replace(" ", "")
        extract_raw = raw[1].split(" from ")
        coordinates = extract_raw[0].split(",")
        child = extract_raw[1].replace(" ", "")
        return cls(name=name, dx=int(coordinates[0]), dy=int(coordinates[1]), child=child)


@dataclass
class BetweenNode(Node):
    left: str
    right: str

    @classmethod
    def from_between_statement(cls, statement: str) -> tuple[str, str, str]:
       raw_nodes = statement.split("between")
       assert len(raw_nodes) == 2
       name = raw_nodes[0].replace(" is ", "")
       child_nodes = raw_nodes[1].split(" and ")
       assert len(child_nodes) == 2
       left = child_nodes[0].replace(" ", "")
       right = child_nodes[1].replace(" ", "")
       return cls(name=name, left=left, right=right)


@dataclass
class LeftMedianNode(Node):
    right: str
    righter: str


@dataclass
class RightMedianNode(Node):
    left: str
    lefter: str
        

def extract_node_from_statement(statement: str):
    if "between" in statement:
        return BetweenNode.from_between_statement(statement)
    elif "at" in statement:
        return LeafNode.from_at_statement(statement)
    return SingleNode.from_distance_statement(statement)


def evaluate_from_node(node_name: str, nodes: dict[str, Node], visited) -> tuple[int, int]:
    print(node_name)
    possible_nodes = nodes[node_name]
    visited.add(node_name)
    for possible_node in possible_nodes:
        if isinstance(possible_node, LeafNode):
            return possible_node.x, possible_node.y
        elif isinstance(possible_node, BetweenNode):
            if possible_node.left not in visited and possible_node.right not in visited:
                x_left, y_left = evaluate_from_node(possible_node.left, nodes, visited)
                x_right, y_right = evaluate_from_node(possible_node.right, nodes, visited)
                return ((x_left + x_right) // 2, (y_left + y_right) // 2)
        elif isinstance(possible_node, LeftMedianNode):
            if possible_node.right not in visited and possible_node.righter not in visited:
                x_right, y_right = evaluate_from_node(possible_node.right, nodes, visited)
                x_righter, y_righter = evaluate_from_node(possible_node.righter, nodes, visited)
                return (2 * x_right) - x_righter, (2 * y_right) - y_righter
        elif isinstance(possible_node, RightMedianNode):
            if possible_node.left not in visited and possible_node.lefter not in visited:
                x_left, y_left = evaluate_from_node(possible_node.left, nodes, visited)
                x_lefter, y_lefter = evaluate_from_node(possible_node.lefter, nodes, visited)
                return (2 * x_left) - x_lefter, (2 * y_left) - y_lefter
        elif isinstance(possible_node, SingleNode):
            if possible_node.child not in visited:
                output = evaluate_from_node(possible_node.child, nodes, visited)
                if not output:
                    continue
                x, y = output
                return x+possible_node.dx, y+possible_node.dy
    

def solution(lines):
    nodes = defaultdict(list)
    for line in lines:
        node = extract_node_from_statement(line)
        nodes[node.name].append(node)
        if isinstance(node, SingleNode):
            # Add Self edge
            nodes[node.child].append(SingleNode(name=node.child, dx=node.dx, dy=node.dy, child=node.name))
        elif isinstance(node, BetweenNode):
            nodes[node.left].append(LeftMedianNode(name=node.left, right=node.name, righter=node.right))
            nodes[node.right].append(RightMedianNode(name=node.right, left=node.name, lefter=node.left))
    
    # coordinates = evaluate_from_node("SHOVEL", nodes, set())
    # print(coordinates)

    x_coordinates = evaluate_from_node("X", nodes, set())
    print(x_coordinates)
    # I give up, this is too hard.
