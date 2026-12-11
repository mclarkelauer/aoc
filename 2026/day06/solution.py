"""Advent of Code 2026, Day 06."""

from __future__ import annotations

from aoclib import AocDay


class Node:
    def __init__(self, node_id: int) -> None:
        self.id = node_id
        self.paths: list[Node] = []
        self.x: int | None = None
        self.y: int | None = None

    def place(self, x: int, y: int) -> None:
        self.x = x
        self.y = y

    def placed(self) -> bool:
        return self.x is not None and self.y is not None

    def add_path(self, node: Node) -> None:
        if node in self.paths:
            return
        self.paths.append(node)

    def is_corner(self) -> bool:
        return len(self.paths) == 2

    def is_edge(self) -> bool:
        return len(self.paths) == 3

    def get_neighbors(self) -> list[Node]:
        return self.paths

    def get_unplaced_neighbors(self) -> list[Node]:
        return [n for n in self.paths if not n.placed()]


class Grid:
    def __init__(self, data: str) -> None:
        self.nodes: dict[int, Node] = {}
        for line in data.splitlines():
            # parse before dash
            raw_id, paths = line.split("-", 1)
            node_id = int(raw_id)

            if node_id in self.nodes:
                n = self.nodes[node_id]
            else:
                n = Node(node_id)
                self.nodes[n.id] = n
            for p in map(int, paths.split(",")):
                if p not in self.nodes:
                    self.nodes[p] = Node(p)
                self.nodes[p].add_path(n)
                n.add_path(self.nodes[p])

        self.grid: dict[int, dict[int, Node]] = {}
        self.size: int | None = None

    def get_node_from_id(self, node_id: int) -> Node:
        return self.nodes[node_id]

    def get_node_from_location(self, row: int, col: int) -> Node | None:
        try:
            return self.grid[row][col]
        except KeyError:
            return None

    def get_neighbors(self, node_id: int) -> list[Node]:
        return self.get_node_from_id(node_id).get_neighbors()

    def set_size(self) -> None:
        self.size = len(self.grid[0])

    def get_size(self) -> int | None:
        return self.size

    def get_center(self) -> Node:
        """Return the node in the exact middle (requires an odd-sized square grid)."""
        size = self.get_size()
        if size is None or size % 2 == 0 or len(self.grid) != size:
            raise ValueError("a center node needs a solved, odd-sized square grid")
        return self.grid[size // 2][size // 2]

    def rotate_clockwise(self) -> None:
        """Rotate the solved square grid 90 degrees clockwise, in place."""
        size = self.get_size()
        if size is None or len(self.grid) != size:
            raise ValueError("can only rotate a solved, square grid")
        # the node at (row, col) moves to (col, size - 1 - row)
        rotated: dict[int, dict[int, Node]] = {r: {} for r in range(size)}
        for row, cols in self.grid.items():
            for col, node in cols.items():
                new_row, new_col = col, size - 1 - row
                rotated[new_row][new_col] = node
                node.place(new_row, new_col)
        self.grid = {r: dict(sorted(cols.items())) for r, cols in rotated.items()}

    def flip(self) -> None:
        """Mirror the solved square grid across its main diagonal, in place."""
        size = self.get_size()
        if size is None or len(self.grid) != size:
            raise ValueError("can only flip a solved, square grid")
        flipped: dict[int, dict[int, Node]] = {r: {} for r in range(size)}
        for row, cols in self.grid.items():
            for col, node in cols.items():
                flipped[col][row] = node
                node.place(col, row)
        self.grid = {r: dict(sorted(cols.items())) for r, cols in flipped.items()}

    def _shift_to(self, targets: dict[int, tuple[int, int]]) -> tuple[int, int] | None:
        """The one (row, col) shift that puts every target node at its target, if any."""
        shifts = set()
        for node_id, (tx, ty) in targets.items():
            node = self.nodes[node_id]
            assert node.x is not None and node.y is not None
            shifts.add((tx - node.x, ty - node.y))
        return shifts.pop() if len(shifts) == 1 else None

    def orient_to_match(self, targets: dict[int, tuple[int, int]]) -> tuple[int, int]:
        """Rotate and flip until every target node sits at its target coordinates.

        The grid is only a patch of a larger plane, so a node's coordinates are its
        grid position plus a constant (row, col) shift. Returns that shift.
        """
        for _ in range(2):
            for _ in range(4):
                shift = self._shift_to(targets)
                if shift is not None:
                    return shift
                self.rotate_clockwise()
            self.flip()
        raise ValueError("no rotation or flip puts every target node at its coordinates")

    def coordinates(self, node_id: int, shift: tuple[int, int]) -> tuple[int, int]:
        node = self.nodes[node_id]
        assert node.x is not None and node.y is not None
        return node.x + shift[0], node.y + shift[1]

    def place(self, node: Node, row: int, col: int) -> None:
        if node.placed():
            raise ValueError(f"node {node.id} is already placed")
        if row not in self.grid:
            self.grid[row] = {}
        self.grid[row][col] = node
        node.place(row, col)

    def place_edge(self, row: int, start: Node) -> None:
        """Walk from a corner along edge nodes to the opposite corner."""
        assert start.is_corner()
        m = start
        col = 0
        while True:
            self.place(m, row, col)
            col += 1
            m = next(o for o in m.get_unplaced_neighbors() if o.is_edge() or o.is_corner())
            if m.is_corner():
                break
        self.place(m, row, col)
        self.set_size()

    def place_row(self, row: int, start: Node) -> None:
        """Fill a row below placed ones, starting from its left-edge node."""
        assert start.is_edge()
        size = self.get_size()
        if size is None:
            raise ValueError("size is unknown; place the first row first")
        self.place(start, row, 0)
        for col in range(1, size):
            above = self.grid[row - 1][col]
            # every neighbor of the node above is placed except the one below it
            (below,) = above.get_unplaced_neighbors()
            self.place(below, row, col)
        assert size == len(self.grid[row])

    def solve_grid(self) -> None:
        # find a corner and set it to 0,0
        corner = next((n for n in self.nodes.values() if n.is_corner()), None)
        if corner is None:
            raise ValueError("No corner node found")
        self.place_edge(0, corner)

        row = 1
        while True:
            left = self.get_node_from_location(row - 1, 0)
            assert left is not None
            start = next((m for m in left.get_unplaced_neighbors() if m.is_edge()), None)
            if start is None:
                break
            self.place_row(row, start)
            row += 1

        left = self.get_node_from_location(row - 1, 0)
        assert left is not None
        (corner,) = left.get_unplaced_neighbors()
        assert corner.is_corner()
        self.place_edge(row, corner)

        assert all(n.placed() for n in self.nodes.values())


class Day06(AocDay):
    def __init__(self) -> None:
        super().__init__(year=int("2026"), day=int("06"), source_file=__file__)

    def solve_part1(self, data: str) -> object:
        grid = Grid(data)
        grid.solve_grid()
        middle = grid.get_center()
        return middle.id

    def solve_part2(self, data: str) -> object:
        grid = Grid(data)
        grid.solve_grid()
        # The light with ID 1 goes at coordinates 47,30.
        # The light with ID 2 goes at coordinates 29,59.
        # The light with ID 3 goes at coordinates 56,35.
        targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        shift = grid.orient_to_match(targets)
        x, y = grid.coordinates(2026, shift)
        return f"{x},{y}"


if __name__ == "__main__":
    raise SystemExit(Day06().run())
