import numpy as np

def make_hours():
    return np.arange(0, 24, 3, dtype=float).tolist()

def vector_report(values):
    values = np.asarray(values, dtype=float)
    return {
        'third': values[2].item(),
        'last': values[-1].item(),
        'middle': values[2:6].tolist(),
        'every_second': values[::2].tolist(),
        'reversed': values[::-1].tolist()
    }

def change_vector(values):
    v = np.asarray(values, dtype=float).copy()
    v[2:5] = 99
    v[1::2] = -1
    return v.tolist()

def cap_above(values, limit):
    v = np.asarray(values, dtype=float).copy()
    v[v > limit] = limit
    return v.tolist()

def celcius_to_fahrenheit(values):
    return (np.asarray(values, dtype=float) * 9 / 5 + 32).tolist()
