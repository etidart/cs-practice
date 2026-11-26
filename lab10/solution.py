import numpy as np

def make_table(rows, columns):
    return np.arange(rows * columns).reshape((rows, columns)).tolist()

def rectangle(matrix, row_start, row_end, col_start, col_end):
    matrix = np.asarray(matrix)
    return matrix[row_start:row_end, col_start:col_end].tolist()

def replace_rectangle(matrix, row_start, row_end, col_start, col_end, value):
    array = np.asarray(matrix).copy()
    array[row_start:row_end, col_start:col_end] = value
    matrix[:] = array.tolist()
    return matrix

def matrix_vector_product(matrix, vector):
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()

def matrix_multiply(left, right):
    return (np.asarray(left) @ np.asarray(right)).tolist()

def transpose_matrix(matrix):
    return np.asarray(matrix).T.tolist()

def solve_system(matrix, vector):
    return np.round(
        np.linalg.solve(np.asarray(matrix), np.asarray(vector)), 6
    ).tolist()

def tensor_channel_mean(tensor):
    return np.mean(np.asarray(tensor), axis=-1).tolist()

def point_distance(first, second):
    distance = np.linalg.norm(
        np.asarray(first) - np.asarray(second), axis=-1
    )
    return np.round(distance, 6).tolist()
