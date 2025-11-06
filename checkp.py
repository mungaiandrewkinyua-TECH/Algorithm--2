# ============================================================
# Algorithm Checkpoint
# Author: Andrew Mungai
# Date: November 2025
# Description: Solutions for Problem 1 and Problem 2
# ============================================================


# ============================================================
# 🧮 Problem 1: Sum of Distinct Elements Using Arrays
# ============================================================

def sum_of_distinct_elements(set1, set2):
    """
    Function to find the sum of all distinct elements
    present in either of the two given sets (arrays).
    """
    sum_distinct = 0

    # Elements from set1 not in set2
    for i in set1:
        if i not in set2:
            sum_distinct += i

    # Elements from set2 not in set1
    for j in set2:
        if j not in set1:
            sum_distinct += j

    return sum_distinct


# Example data for Problem 1
set1 = [3, 1, 7, 9]
set2 = [2, 4, 1, 9, 3]

# Output for Problem 1
print("============================================")
print("PROBLEM 1: Sum of Distinct Elements")
print("Set 1:", set1)
print("Set 2:", set2)
print("Sum of distinct elements:", sum_of_distinct_elements(set1, set2))
print("============================================\n")



# ============================================================
# 🧠 Problem 2: Dot Product and Orthogonal Vectors
# ============================================================

def dot_product(v1, v2):
    """
    Function to calculate the dot (scalar) product of two vectors.
    """
    ps = 0
    for i in range(len(v1)):
        ps += v1[i] * v2[i]
    return ps


def check_orthogonal(v1, v2):
    """
    Function to check whether two vectors are orthogonal.
    Two vectors are orthogonal if their dot product is zero.
    """
    result = dot_product(v1, v2)
    print("Dot product =", result)
    if result == 0:
        print("Vectors are orthogonal.")
    else:
        print("Vectors are not orthogonal.")


# Example data for Problem 2
v1 = [1, 2, 3]
v2 = [-3, -2, 1]

# Output for Problem 2
print("PROBLEM 2: Dot Product and Orthogonality Check")
print("Vector 1:", v1)
print("Vector 2:", v2)
check_orthogonal(v1, v2)
print("============================================")
