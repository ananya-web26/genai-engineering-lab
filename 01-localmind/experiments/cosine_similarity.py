import math

vector_a = [1, 2, 3]
vector_b = [2, 4, 6]


def dot_product(a, b):
    result = 0

    for i in range(len(a)):
        result += a[i] * b[i]

    return result


def magnitude(a):
    total = 0

    for value in a:
        total += value ** 2

    return math.sqrt(total)


def cosine_similarity(a, b):
    dot = dot_product(a, b)

    mag_a = magnitude(a)
    mag_b = magnitude(b)

    return dot / (mag_a * mag_b)


def euclidean_distance(a, b):
    total = 0

    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2

    return math.sqrt(total)


print("Euclidean Distance:",
      euclidean_distance([1, 2], [4, 6]))

print("Cosine Similarity:", cosine_similarity(vector_a, vector_b))