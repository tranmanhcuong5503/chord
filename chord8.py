# chord_bai8.py
import bisect

class Node:
    def __init__(self, node_id, m, ring):
        self.id = node_id
        self.m = m
        self.size = 2 ** m
        self.ring = ring
        self.successor = None
        self.predecessor = None
        self.finger = [None] * m

    def __repr__(self):
        return f"Node({self.id})"

    def in_interval(self, x, a, b, inclusive_right=False):
        """Kiểm tra x có thuộc (a, b] hay (a, b) trong vòng tròn"""
        if a < b:
            return a < x <= b if inclusive_right else a < x < b
        if a > b:  # wrap around
            return x > a or x <= b if inclusive_right else x > a or x < b
        return inclusive_right and x == b

    def closest_preceding_finger(self, key):
        for i in range(self.m - 1, -1, -1):
            f = self.finger[i]
            if f and self.in_interval(f.id, self.id, key):
                return f
        return self

    def find_successor(self, key):
        if self.in_interval(key, self.id, self.successor.id, inclusive_right=True):
            return self.successor
        n0 = self.closest_preceding_finger(key)
        if n0 == self:
            return self.successor.find_successor(key)
        return n0.find_successor(key)

    def init_finger_table(self):
        for i in range(self.m):
            start = (self.id + 2**i) % self.size
            self.finger[i] = self.ring.find_node_by_key(start)

class ChordRing:
    def __init__(self, m=5):
        self.m = m
        self.size = 2 ** m
        self.nodes = {}
        self.sorted_ids = []

    def add_node(self, node_id):
        node = Node(node_id, self.m, self)
        bisect.insort(self.sorted_ids, node_id)
        self.nodes[node_id] = node
        self._update_all()
        return node

    def _update_all(self):
        for idx, nid in enumerate(self.sorted_ids):
            node = self.nodes[nid]
            succ_id = self.sorted_ids[(idx + 1) % len(self.sorted_ids)]
            pred_id = self.sorted_ids[(idx - 1) % len(self.sorted_ids)]
            node.successor = self.nodes[succ_id]
            node.predecessor = self.nodes[pred_id]
            node.init_finger_table()

    def find_node_by_key(self, key):
        idx = bisect.bisect_left(self.sorted_ids, key)
        if idx == len(self.sorted_ids):
            idx = 0
        return self.nodes[self.sorted_ids[idx]]

    def lookup(self, start_id, key):
        cur = self.nodes[start_id]
        path = [cur.id]
        while not cur.in_interval(key, cur.id, cur.successor.id, inclusive_right=True):
            nxt = cur.closest_preceding_finger(key)
            if nxt == cur:
                nxt = cur.successor
            cur = nxt
            path.append(cur.id)
        path.append(cur.successor.id)
        return cur.successor, path

    def print_fingers(self):
        for nid in self.sorted_ids:
            node = self.nodes[nid]
            print(f"Node {nid:2d} -> succ={node.successor.id:2d}, pred={node.predecessor.id:2d}, "
                  f"fingers={[f.id for f in node.finger]}")

# ----------------- DEMO -----------------
if __name__ == "__main__":
    ring = ChordRing(m=5)

    # Thêm các node
    for nid in [3, 7, 10, 20, 25]:
        ring.add_node(nid)

    print("=== Finger Tables ===")
    ring.print_fingers()

    # Lookup các key
    keys = [5, 15, 23]
    print("\n=== Lookups (start từ node 3) ===")
    for k in keys:
        succ, path = ring.lookup(3, k)
        print(f"Key {k:2d} -> successor {succ.id:2d}, path: {path}")
