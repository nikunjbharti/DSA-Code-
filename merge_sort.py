def merge_array(left, right):
    result = [] 
    n,m = len(left), len(right)
    i, j = 0,0
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        result.extend(left[i:])
    elif j<m:
        result.extend(right[j:])
    return result

def sort_arr(array):
    n = len(array)
    if n<=1:
        return array
    mid = n//2
    left_arr = array[:mid]
    right_arr = array[mid:]
    left = sort_arr(left_arr)
    right = sort_arr(right_arr)
    return merge_array(left , right)
    
