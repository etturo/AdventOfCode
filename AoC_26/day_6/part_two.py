import sys

from collections import deque


sys.setrecursionlimit(10000)


class Node:
    def __init__(self, id: str) -> None:
        self.__id = id
        self.__neighbours: list[Node] = []
        self.__eccentricity: int
        self.__x: int
        self.__y: int

    def addNeighbour(self, neighbour: Node) -> None:
        self.__neighbours.append(neighbour)

    def getId(self) -> str:
        return self.__id

    def getNeighbours(self) -> list[Node]:
        return self.__neighbours

    def setEccentricity(self, ecc: int) -> None:
        self.__eccentricity = ecc

    def getEccentricity(self) -> int:
        return self.__eccentricity

    def setCoordinates(self, x: int, y: int) -> None:
        self.__x = x
        self.__y = y

    def getCoordinates(self) -> tuple[int, int]:
        return (self.__x, self.__y)


class Graph:
    def __init__(self) -> None:
        self.__map: dict[str, Node] = {}
        self.__space_map: dict[tuple[int, int], Node] = {}
        self.__node_placed: set[Node] = set()

    def _connect_two_nodes(self, id_1: str, id_2: str) -> None:
        if id_2 not in self.__map.keys():
            self.__map[id_2] = Node(id_2)
        self.__map[id_1].addNeighbour(self.__map[id_2])
        self.__map[id_2].addNeighbour(self.__map[id_1])

    def getCoordinatesByNode(self, node: Node) -> tuple[int, int]:
        for c, n in self.__space_map.items():
            if n == node:
                return c

    def getCoordinatesByNodeId(self, node_id: str) -> tuple[int, int]:
        for c, n in self.__space_map.items():
            if n.getId() == node_id:
                return c

    def parse(self, input: str) -> None:
        lines = input.split()
        for line in lines:
            node_id = line.split("-")[0]
            self.__map[node_id] = Node(node_id)
        for line in lines:
            splitted = line.split("-")
            node_id = splitted[0]
            neighbours = splitted[1].split(",")
            for neighbour in neighbours:
                self._connect_two_nodes(node_id, neighbour)

    def printCoordinates(self) -> None:
        for coord, node in self.__space_map.items():
            print(f"{node.getId()} node is in {coord}")

    def _find_max_distance_from(self, starting_node_id: str) -> int:
        visited: set[str] = {starting_node_id}
        queue = deque()
        queue.append(starting_node_id)
        distances: dict[str, int] = {starting_node_id: 0}
        while len(queue) > 0:
            current_node = queue.popleft()
            current_distance = distances[current_node]
            for neighbour in self.__map[current_node].getNeighbours():
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
                    distances[neighbour] = current_distance + 1
        return max(distances.values())

    def _calculate_eccentricity(self) -> None:
        for node_id in self.__map.keys():
            self.__map[node_id].setEccentricity(self._find_max_distance_from(node_id))
            print(f"The eccentricity of {node_id} is {self.__map[node_id].getEccentricity()}")

    def findCenter(self) -> Node:
        self._calculate_eccentricity()
        min_eccentricity: int = sys.maxsize
        min_ecc_node: Node
        for node in self.__map.values():
            if node.getEccentricity() < min_eccentricity:
                min_eccentricity = node.getEccentricity()
                min_ecc_node = node
        return min_ecc_node

    def _add_node_to_space_map(self, node: Node, x: int, y: int) -> None:
        node.setCoordinates(x, y)
        self.__space_map[(x, y)] = node
        self.__node_placed.add(node)

    def _remove_node_to_space_map(self, x: int, y: int) -> None:
        node = self.__space_map.pop((x, y))
        self.__node_placed.remove(node)

    def _is_space_occupied(self, x: int, y: int) -> bool:
        return (x, y) in self.__space_map

    def _is_node_placed(self, node: Node) -> bool:
        return node in self.__node_placed

    @staticmethod
    def manhattan(p: tuple[int, int], q: tuple[int, int]) -> int:
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    def _list_the_placed_neighbours(self, node: Node) -> list[Node]:
        return [n for n in node.getNeighbours() if self._is_node_placed(n)]

    def _get_next_most_constrained_node(self) -> tuple[Node | None, list[Node]]:
        best_node: Node | None = None
        best_placed: list[Node] = []
        seen: set[Node] = set()

        for placed_node in self.__node_placed:
            for candidate in placed_node.getNeighbours():
                if candidate in seen or self._is_node_placed(candidate):
                    continue
                seen.add(candidate)
                placed_nbs = self._list_the_placed_neighbours(candidate)
                if len(placed_nbs) > len(best_placed):
                    best_node = candidate
                    best_placed = placed_nbs
                    if len(best_placed) >= 3:
                        return best_node, best_placed

        return best_node, best_placed

    def _assign_coordinates(self) -> bool:
        nodes = list(self.__map.values())
        self._add_node_to_space_map(nodes[0], 0, 0)
        return self._assign_coordinates_recursive()

    def _assign_coordinates_recursive(self) -> bool:
        if len(self.__node_placed) == len(self.__map):
            return True

        next_node, placed_n_ns = self._get_next_most_constrained_node()
        if next_node is None or len(placed_n_ns) == 0:
            return False

        anchor_x, anchor_y = placed_n_ns[0].getCoordinates()
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        for dx, dy in directions:
            cand_x = anchor_x + dx
            cand_y = anchor_y + dy

            if self._is_space_occupied(cand_x, cand_y):
                continue

            if all(
                self.manhattan((cand_x, cand_y), p.getCoordinates()) == 1
                for p in placed_n_ns
            ):
                self._add_node_to_space_map(next_node, cand_x, cand_y)
                if self._assign_coordinates_recursive():
                    return True
                self._remove_node_to_space_map(cand_x, cand_y)

        return False

    def getSpaceMap(self):
        return self.__space_map


def apply_symmetry(x: int, y: int, mode: int) -> tuple[int, int]:
    transforms = (
        (x, y),
        (-y, x),
        (-x, -y),
        (y, -x),
        (-x, y),
        (-y, -x),
        (x, -y),
        (y, x),
    )
    return transforms[mode]


def orient_grid(
    space_map: dict[tuple[int, int], Node],
    targets: dict[str, tuple[int, int]],
) -> dict[tuple[int, int], Node]:
    node_to_rel: dict[str, tuple[int, int]] = {
        node.getId(): coord for coord, node in space_map.items()
    }

    for mode in range(8):
        deltas: set[tuple[int, int]] = set()
        for node_id, target in targets.items():
            rx, ry = apply_symmetry(*node_to_rel[node_id], mode)
            deltas.add((target[0] - rx, target[1] - ry))
        if len(deltas) == 1:
            dx, dy = next(iter(deltas))
            oriented_space_map: dict[tuple[int, int], Node] = {}
            for coord, node in space_map.items():
                tx, ty = apply_symmetry(*coord, mode)
                fx, fy = tx + dx, ty + dy
                node.setCoordinates(fx, fy)
                oriented_space_map[(fx, fy)] = node
            return oriented_space_map

    raise ValueError("No symmetry aligns the anchor nodes with the target coordinates.")


if __name__ == "__main__":
    input_txt: str = ""
    with open("input.txt", "r") as f:
        input_txt = f.read()
    graph = Graph()
    graph.parse(input_txt)
    graph._assign_coordinates()
    # graph.printCoordinates()
    anchors = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    oriented_map = orient_grid(graph.getSpaceMap(), anchors)
    for k, v in oriented_map.items():
        if v.getId() == "2026":
            print(k)