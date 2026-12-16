# Football league table

results = [
    ("Paxtakor", "Navbahor", 2, 1),
    ("Bunyodkor", "Paxtakor", 0, 0),
    ("Navbahor", "Bunyodkor", 3, 2),
]

points = {}
for home, away, hg, ag in results:
    # make sure both teams are in the table
    if home not in points:
        points[home] = 0
    if away not in points:
        points[away] = 0

    if hg > ag:
        points[home] += 3
    elif hg < ag:
        points[away] += 3
    else:
        points[home] += 1
        points[away] += 1

table = sorted(points.items(), key=lambda team: team[1], reverse=True)

place = 1
for team, pts in table:
    word = "pt" if pts == 1 else "pts"
    print(f"{place}. {team} - {pts} {word}")
    place += 1
