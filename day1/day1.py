from helpers import File
from typing import List
from collections import defaultdict
import heapq

def get_ids(path: str = "text.txt") -> List[int]:
    file = File(path)
    return [int(num) for num in file.lines()]

def find_k_common_ids(ids: List[int], k: int, most_common: bool = True) -> List[int]:
    """
    Finds the k most/least common ids, if most_common = True, k most common ids are found, if most_common = False, k least common ids are found
    """
    # Count frequency of ids -> Time: O(n), Space: O(n)
    freq = defaultdict(int)
    for id in ids:
        freq[id] += 1

    # Iterate through ids O(n) and add to max/min heap O(log k) with freq as heap key
    # if most_common -> min heap
    # if least common -> max heap
    # if heap > k, pop O(log k)
    # resulting heap is most/least common
    # therefore, Time: O(n log k), Space: O(k)
    heap = []
    for id, f in freq.items():
        heap_key = f if most_common else -f
        heapq.heappush(heap, (heap_key, id))
        if len(heap) > k:
            heapq.heappop(heap)

    # All in all complexity:
    # Time: O(n log k), Space: O(n)

    return [id for _, id in heap]

def multiply_array(arr: List[int]) -> int:
    res = 1
    for num in arr:
        res *= num
    return res


def main():
    file = File("input.txt")
    ids = [int(num) for num in file.lines()]
    three_most_common = find_k_common_ids(ids=ids, k=3, most_common=True)
    three_least_common = find_k_common_ids(ids=ids, k=3, most_common=False)
    print(f"3 most common ids are: {three_most_common}")
    print(f"multiplying the 3 most common ids: {multiply_array(three_most_common)}")
    print(f"3 least common ids are: {three_least_common}")
    print(f"multiplying the 3 least common ids: {multiply_array(three_least_common)}")

if __name__ == "__main__":
    main()
