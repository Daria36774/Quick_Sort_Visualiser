def quick_sort(arr, start=0, end=None):
    if end is None:
        end = len(arr) - 1
    if start < end:
        pivot_index = yield from partition(arr, start, end)
        yield from quick_sort(arr, start, pivot_index - 1)
        yield from quick_sort(arr, pivot_index + 1, end)
    yield arr 


def partition(arr, start, end):
    pivot = arr[end]
    i = start - 1

    for j in range(start, end):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]  
            yield arr  
    arr[i + 1], arr[end] = arr[end], arr[i + 1] 
    yield arr
    return i + 1
