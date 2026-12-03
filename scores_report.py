# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:53:49 2026

@author: USER
"""

scores = {}

try:
    with open("scores.txt") as file:
        for line in file:
            name, score = line.strip().split(",")

            try:
                score = int(score)
            except ValueError:
                continue

            scores[name] = score

    print(scores["Karim"])
    print(len(scores))

    scores["Maya"] = 88
    scores.pop("Nour", None)

    with open("scores.txt", "w") as file:
        for name, score in scores.items():
            file.write(f"{name},{score}\n")

    with open("pass.txt", "w") as file:
        for name, score in scores.items():
            if score >= 60:
                file.write(name + "\n")

except FileNotFoundError:
    print("File not found.")