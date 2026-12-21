
from collections import deque


class Graph:

    def __init__(self):
        self.adjacency_list = {}

    # Menambahkan lokasi ke dalam graph
    def add_location(self, location):
        if location not in self.adjacency_list:
            self.adjacency_list[location] = []

    # Menghubungkan dua lokasi
    def add_edge(self, location1, location2):
        self.add_location(location1)
        self.add_location(location2)

        self.adjacency_list[location1].append(location2)
        self.adjacency_list[location2].append(location1)

    # Menampilkan hubungan antar lokasi
    def display_graph(self):
        for location, connections in self.adjacency_list.items():
            print(location, "->", connections)

    # Mencari jalur menggunakan BFS
    def bfs(self, start):
        if start not in self.adjacency_list:
            return []

        visited = set()
        queue = deque([start])
        result = []

        visited.add(start)

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbor in self.adjacency_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return result
