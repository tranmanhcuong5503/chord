import bisect

class ChordNode:
    def __init__(self, node_id, m, all_nodes):
        self.id = node_id
        self.m = m
        self.n = 2 ** m
        self.all_nodes = all_nodes  
        self.finger_table = []
        self.build_finger_table()

    def successor(self, key):
        """Tìm node kế nhiệm của key (theo vòng tròn)."""
        for nid in sorted(self.all_nodes):
            if nid >= key:
                return nid
        return min(self.all_nodes) 

    def build_finger_table(self):
        self.finger_table = []
        for i in range(1, self.m + 1):
            start = (self.id + 2 ** (i - 1)) % self.n
            succ = self.successor(start)
            self.finger_table.append((start, succ))

    def __str__(self):
        lines = [f"Node {self.id}:"]
        for i, (start, succ) in enumerate(self.finger_table, start=1):
            lines.append(f"  Finger {i}: start={start}, succ={succ}")
        return "\n".join(lines)

class ChordRing:
    def __init__(self, m, node_ids):
        self.m = m
        self.node_ids = sorted(node_ids)
        self.nodes = {}
        self.build_nodes()

    def build_nodes(self):
        self.nodes = {}
        for nid in self.node_ids:
            self.nodes[nid] = ChordNode(nid, self.m, self.node_ids)

    def add_node(self, nid):
        if nid not in self.node_ids:
            self.node_ids.append(nid)
            self.node_ids.sort()
            self.build_nodes()

    def print_finger_tables(self):
        for nid in sorted(self.nodes):
            print(self.nodes[nid])
            print("-")

    def find(self, k):
        """Tra cứu node lưu trữ key k"""
        for nid in sorted(self.node_ids):
            if nid >= k:
                return nid
        return min(self.node_ids)


m = 4
init_nodes = [1, 5, 9, 12]
ring = ChordRing(m, init_nodes)

print("Finger tables ban đầu:")
ring.print_finger_tables()

    print("\nThêm node 7...")
    ring.add_node(7)
    ring.print_finger_tables()

    for k in [0, 3, 7, 8, 14]:
        print(f"Key {k} được lưu ở node {ring.find(k)}")
