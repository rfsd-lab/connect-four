# scoreboard.py
import os

SCORES_FILE = "scores.txt"


def clean_name(name):
    """Trims whitespace and capitalizes the first letter."""
    return name.strip().capitalize()


def load_scores():
    """Loads scores from scores.txt into a dictionary."""
    scores = {}
    if not os.path.exists(SCORES_FILE):
        return scores

    with open(SCORES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or "," not in line:
                continue
            name, wins = line.rsplit(",", 1)
            scores[name] = int(wins)
    return scores


def save_scores(scores):
    """Writes all player scores back to scores.txt."""
    with open(SCORES_FILE, "w", encoding="utf-8") as f:
        for name, wins in scores.items():
            f.write(f"{name},{wins}\n")


def add_win(scores, name):
    """Increments a player's win count in O(1) average time."""
    if name in scores:
        scores[name] += 1
    else:
        scores[name] = 1


def better(a, b):
    """Returns True if pair a ranks higher than pair b (more wins, then alphabetical)."""
    if a[1] != b[1]:
        return a[1] > b[1]
    return a[0] < b[0]


def sift_down(heap, i):
    """Moves the item at index i down the heap until it ranks above both children."""
    n = len(heap)
    while True:
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and better(heap[left], heap[largest]):
            largest = left
        if right < n and better(heap[right], heap[largest]):
            largest = right

        if largest == i:
            break

        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest


def build_heap(pairs):
    """Builds a max-heap from a list of (name, wins) pairs in O(n) time."""
    heap = list(pairs)
    for i in range((len(heap) // 2) - 1, -1, -1):
        sift_down(heap, i)
    return heap


def pop_max(heap):
    """Removes and returns the highest-ranking (name, wins) pair in O(log n) time."""
    top = heap[0]
    last = heap.pop()
    if heap:
        heap[0] = last
        sift_down(heap, 0)
    return top


def top_players(scores, k):
    """Returns up to k top players using a max-heap without mutating scores."""
    heap = build_heap(list(scores.items()))
    result = []
    while len(result) < k and heap:
        result.append(pop_max(heap))
    return result
