def sorting_merge():
    // Online Java Compiler (Editor)
    # // Write and run Java online using this editor.

    # class Main {
    # public static void main(String[] args) {
    #     int[] arr = {38, 27, 43, 3, 9, 82, 10};
    #     int[] sorted = merge_sort(arr);
    #     System.out.print("Output: ");
    #     for(int ele : sorted){
    #         System.out.print(ele+" ");
    #     }
    # }
    # public static int[] merge_sort(int[] arr){
    #     if(arr.length == 1){
    #         return arr;
    #     }
    #     int[] left = new int[arr.length / 2];
    #     int[] right;
    #     int n = 0;
    #     if(arr.length % 2 == 0){
    #         right = new int[arr.length / 2];
    #     }
    #     else{
    #         right = new int[(arr.length / 2) + 1];
    #     }
    #     int i = 0;
    #     int j = 0;
    #     while(i < (arr.length) / 2){
    #         left[i] = arr[i];
    #         i++;
    #     }
    #     System.out.print("LEFT: ");
    #     for(int ele : left){
    #         System.out.print(ele+" ");
    #     }
    #     System.out.println();
    #     while(i < arr.length){
    #         right[j] = arr[i];
    #         j++;
    #         i++;
    #     }
    #     System.out.print("RIGHT: ");
    #     for(int ele : right){
    #         System.out.print(ele+" ");
    #     }
    #     System.out.println();
    #     int[] left_sorted = merge_sort(left);
    #     int[] right_sorted = merge_sort(right);
    #     return merge(left_sorted, right_sorted);
    # }
    # public static int[] merge(int[] left, int[] right){
    #     int[] merged = new int[left.length + right.length];
    #     int i = 0;
    #     int j = 0;
    #     int k = 0;
    #     while(i < left.length && j < right.length){
    #         if(left[i] < right[j]){
    #             merged[k] = left[i];
    #             i++; 
    #         }
    #         else{
    #             merged[k] = right[j];
    #             j++;
    #         }
    #         k++;
    #     }
    #     while(i < left.length){
    #         merged[k] = left[i];
    #         i++;
    #         k++;
    #     }
    #     while(j < right.length){
    #         merged[k] = right[j];
    #         j++;
    #         k++;
    #     }
    #     return merged;
    # }
    # }
    arr = [6,4,3,7,2,8,1]
    def merge_sort(arr):
        if len(arr) == 1:
            return arr
        mid = len(arr) // 2
        left = merge_sort(arr[:mid])
        right = merge_sort(arr[mid:])
        return merge(left, right)
    def merge(left, right):
        i = 0
        j = 0
        res = []
        while(i < len(left) and j < len(right)):
            if left[i] < right[j]:
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                j += 1
        while(i < len(left)):
            res.append(left[i])
            i += 1
        while(j < len(right)):
            res.append(right[j])
            j += 1
        return res
    print(merge_sort(arr))

def sorting_bubble():
    arr = [6,4,3,7,2,8,1]
    for i in range(len(arr)-1):
        for j in range(len(arr)-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    print(arr)

def sorting_selection():
    arr = [6,4,3,7,2,8,1]
    for i in range(len(arr)-1):
        min = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min]:
                min = j
        arr[i], arr[min] = arr[min], arr[i]
    print(arr)

def sorting_insertion():
    arr = [6,4,3,7,2,8,1]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while(j >= 0 and arr[j] > key):
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    print(arr)

def sorting_quick():
    arr = [6,4,3,7,2,8,1]
    def quick_sort(arr):
        if len(arr) <= 1:
            return arr
        pivot = arr[-1]
        left = [x for x in arr[:-1] if x <= pivot]
        right = [x for x in arr[:-1] if x > pivot]
        return quick_sort(left) + [pivot] + quick_sort(right)
    print(quick_sort(arr))
    
def sorting_heap():
    arr = [6,4,3,7,2,8,1]
    def heapify(arr, n, i):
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
    def heap_sort(arr):
        n = len(arr)
        for i in range(n // 2 - 1, -1, -1):
            heapify(arr, n, i)
        for i in range(n-1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]
            heapify(arr, i, 0)
        return arr
    print(heap_sort(arr))
    
sorting_heap()
