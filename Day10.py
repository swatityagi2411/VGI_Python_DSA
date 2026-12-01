#__________Heap and Heap sort____________#

#Parent of i: ⌊i/2⌋, for i > 1 (i-1)/2
#Left child: 2i+1
#Right child: 2i + 2
#A child exists only if its index is at most n.


def heapify(arr, n, i):
    """Maintain the max-heap property for subtree rooted at index i (0-based)."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def build_max_heap(arr):
    """Convert an unsorted list into a max-heap in-place."""
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)


def heap_sort(arr):
    """Sort a list in ascending order in-place using heap sort."""
    n = len(arr)
    build_max_heap(arr)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)

    return arr


if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("Original array:", data)

    heap_arr = data.copy()
    build_max_heap(heap_arr)
    print("Max-Heap:", heap_arr)

    sorted_arr = data.copy()
    heap_sort(sorted_arr)
    print("Sorted array:", sorted_arr)

