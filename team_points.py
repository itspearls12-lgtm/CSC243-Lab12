# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 11:54:22 2026

@author: USER
"""

scores = {}
teams = {}


def points_by_team(scores, teams):
    result = {}

    for team in teams:
        total = 0

        for player in teams[team]:
            total += scores[player]

        result[team] = total

    return result


try:
    with open("players.txt") as file:
        for line in file:
            if line.strip() == "":
                continue

            name, points, team = line.split()
            points = int(points)

            scores[name] = points

            if team not in teams:
                teams[team] = []

            teams[team].append(name)

    print("Scores:", scores)
    print("Teams:", teams)
    print("Points by team:", points_by_team(scores, teams))

except FileNotFoundError:
    print("File not found.")