import sys

from collections import deque


class Node:
    def __init__(self, id: str) -> None:
        self.__id = id
        self.__neighbours: list[Node] = []
        self.__eccentricity: int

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


class Graph:
    def __init__(self) -> None:
        self.__map: dict[str, Node] = {}

    def _connect_two_nodes(self, id_1: str, id_2: str) -> None:
        if id_2 not in self.__map.keys():
            self.__map[id_2] = Node(id_2)
        self.__map[id_1].addNeighbour(id_2)
        self.__map[id_2].addNeighbour(id_1)

    def parse(self, input: str) -> None:
        lines = input.split()
        # Adding all the nodes in the map
        for line in lines:
            node_id = line.split("-")[0]
            self.__map[node_id] = Node(node_id)
        # Adding all the neighbours to the Nodes
        for line in lines:
            splitted = line.split("-")
            node_id = splitted[0]
            neighbours = splitted[1].split(",")
            for neighbour in neighbours:
                self._connect_two_nodes(node_id, neighbour)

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



if __name__ == "__main__":
    input_txt: str = ""
    with open("input.txt", "r") as f:
        input_txt =f.read()
    graph = Graph()
    graph.parse(input_txt)
    print(f"The center node id is: {graph.findCenter().getId()}")
