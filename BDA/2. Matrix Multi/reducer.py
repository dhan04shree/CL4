import sys
from collections import defaultdict

current_key = None
values = []

def compute_result(key, values):
    A = {}
    B = {}
    
    for val in values:
        matrix, k, v = val.split(",")
        k, v = int(k), int(v)
        
        if matrix == "A":
            A[k] = v
        else:
            B[k] = v
    
    result = 0
    for k in A:
        if k in B:
            result += A[k] * B[k]
    
    print(f"{key}\t{result}")

for line in sys.stdin:
    key, value = line.strip().split("\t")
    
    if key == current_key:
        values.append(value)
    else:
        if current_key:
            compute_result(current_key, values)
        current_key = key
        values = [value]

if current_key:
    compute_result(current_key, values)