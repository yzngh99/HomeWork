import numpy as np

arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]])

print("1. Element at third row, first column:")
print(arr[2, 0])

print("\n2. Second column:")
print(arr[:, 1])

print("\n3. Data type of array elements:")
print(arr.dtype)

arr_copy = arr.copy()
arr_copy[0, 0] = 999
print("\n4. Copy of array after modification:")
print(arr_copy)
print("Original array (not affected):")
print(arr)

arr_view = arr.view()
arr_view[0, 0] = 111
print("\n5. View of array after modification:")
print(arr_view)
print("Original array (affected):")
print(arr)

print("\n6. Shape of the array:")
print(arr.shape)

print("\n7. Elements with their positions:")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"Element at row {i}, column {j} = {arr[i, j]}")

new_arr = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])

print("\n8. Vertical join:")
print(np.vstack((arr, new_arr)))

print("\n8. Horizontal join:")
print(np.hstack((arr, new_arr)))

print("\n9. Split array based on columns:")
split_arrays = np.hsplit(arr, 3)
for i, sub_array in enumerate(split_arrays):
    print(f"Array {i+1}:")
    print(sub_array)

print("\n10. Position of value 60:")
print(np.where(arr == 60))

print("\n11. Sorted array:")
print(np.sort(arr))

print("\n12. Elements greater than 50:")
print(arr[arr > 50])

print("\n13. Random 2x3 array (1 to 100):")
print(np.random.randint(1, 101, size=(2, 3)))

print("\n14. Square root of the array:")
print(np.sqrt(arr))