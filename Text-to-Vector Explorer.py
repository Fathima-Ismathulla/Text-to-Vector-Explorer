
# ============================================================
# TEXT-TO-VECTOR EXPLORER
# PRACTICAL NUMPY MINI PROJECT
# ============================================================


# ============================================================
# STEP 1: IMPORT LIBRARIES
# ============================================================

import numpy as np
import matplotlib.pyplot as plt


# ============================================================
# STEP 2: CREATE WORDS WITH MANUAL VECTORS
# 5 CATEGORIES - 25 WORDS
# ============================================================

data = {

    # TECHNOLOGY
    "computer": [2, 3],
    "laptop": [3, 4],
    "mobile": [2, 5],
    "keyboard": [4, 3],
    "internet": [3, 5],

    # FOOD
    "apple": [8, 2],
    "orange": [9, 3],
    "banana": [8, 4],
    "pizza": [9, 5],
    "burger": [8, 6],

    # ANIMALS
    "cat": [2, 8],
    "dog": [3, 8],
    "lion": [4, 9],
    "tiger": [5, 9],
    "elephant": [3, 10],

    # SPORTS
    "cricket": [6, 2],
    "football": [6, 3],
    "tennis": [7, 2],
    "basketball": [7, 3],
    "badminton": [6, 4],

    # VEHICLES
    "car": [10, 1],
    "bus": [10, 2],
    "bike": [9, 1],
    "train": [10, 3],
    "aeroplane": [9, 2]

}


# ============================================================
# STEP 3: DISPLAY EACH WORD, VECTOR AND DIMENSIONS
# ============================================================

print("\n========== TEXT TO VECTOR EXPLORER ==========\n")

print("\nTOTAL WORDS:", len(data))

for word, vector in data.items():

    print("\nWord:", word)

    print("Vector:", vector)

    print("Dimensions:", len(vector))

    print("--------------------------------------")


# ============================================================
# STEP 4: COMPARE TWO VECTORS
# ============================================================

print("\n========== VECTOR COMPARISON ==========")

word1 = "cat"
word2 = "dog"

vector1 = np.array(data[word1])
vector2 = np.array(data[word2])

print("\nFirst Word:", word1)
print("First Vector:", vector1)

print("\nSecond Word:", word2)
print("Second Vector:", vector2)


# ============================================================
# STEP 5: CALCULATE DISTANCE BETWEEN TWO VECTORS
# USING EUCLIDEAN DISTANCE
# ============================================================

distance = np.linalg.norm(vector1 - vector2)

print("\nDistance Between", word1, "and", word2, ":", distance)


# ============================================================
# STEP 6: IDENTIFY THE CLOSEST WORDS
# ============================================================


print("\n========== CLOSEST VECTOR PAIR ==========")

words = list(data.keys())

minimum_distance = float("inf")

closest_pairs = []

for i in range(len(words)):

    for j in range(i + 1, len(words)):

        word1 = words[i]
        word2 = words[j]

        v1 = np.array(data[word1])
        v2 = np.array(data[word2])

        distance = np.linalg.norm(v1 - v2)

        if distance < minimum_distance:

            minimum_distance = distance

            closest_pairs = [(word1, word2)]

        elif distance == minimum_distance:

            closest_pairs.append((word1, word2))


print("\nMinimum Distance:", minimum_distance)

print("\nAll Closest Pairs:")

for pair in closest_pairs:

    print(pair)


# ============================================================
# STEP 7: DISPLAY ALL VECTOR PAIRS AND THEIR DISTANCES
# ============================================================

print("\n======================================")
print("      ALL VECTOR DISTANCES")
print("======================================")

for i in range(len(words)):

    for j in range(i + 1, len(words)):

        word1 = words[i]
        word2 = words[j]

        v1 = np.array(data[word1])
        v2 = np.array(data[word2])

        distance = np.linalg.norm(v1 - v2)

        print(word1, "<->", word2, ":", round(distance, 2))


# ============================================================
# STEP 8: BONUS - 2D VECTOR VISUALIZATION
# USING MATPLOTLIB
# ============================================================

plt.figure(figsize=(12, 8))

for word, vector in data.items():

    x = vector[0]
    y = vector[1]

    plt.scatter(x, y, s=80)

    plt.text(x + 0.05, y + 0.05, word, fontsize=9)

plt.xlabel("Dimension 1")

plt.ylabel("Dimension 2")

plt.title("Text-to-Vector Explorer")

plt.grid(True)

plt.tight_layout()

plt.show()


# ============================================================
# STEP 9: FINAL PROJECT SUMMARY
# ============================================================

print("\n======================================")
print("          PROJECT SUMMARY")
print("======================================")

print("Total Words:", len(data))

print("Total Categories: 5")

print("Vector Dimensions: 2")

print("Vector Comparison: Completed")

print("Distance Calculation: Completed")

print("Closest Vector Identification: Completed")

print("2D Visualization: Completed")

print("\nTEXT-TO-VECTOR EXPLORER COMPLETED!")
