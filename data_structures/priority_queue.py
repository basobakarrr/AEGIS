import heapq


class PriorityQueue:

    def __init__(self):
        self.heap = []

    # Menambahkan laporan berdasarkan prioritas
    def enqueue(self, report):

        priorities = {
            'kritis': 1,
            'tinggi': 2,
            'sedang': 3,
            'rendah': 4
        }

        priority = priorities.get(report.risk_level, 5)

        heapq.heappush(
            self.heap,
            (priority, report.reported_at, report.id, report)
        )

    # Mengambil laporan dengan prioritas tertinggi
    def dequeue(self):
        if self.is_empty():
            return None

        return heapq.heappop(self.heap)[3]

    # Melihat laporan dengan prioritas tertinggi
    def peek(self):
        if self.is_empty():
            return None

        return self.heap[0][3]

    # Memeriksa antrean kosong
    def is_empty(self):
        return len(self.heap) == 0

    # Menghitung jumlah antrean
    def size(self):
        return len(self.heap)
