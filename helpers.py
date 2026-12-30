# selection sort: puts the most frequent mood first
def sort_by_count(rows):
    for i in range(len(rows)):
        best = i
        for j in range(i + 1, len(rows)):
            if rows[j][1] > rows[best][1]:
                best = j
        rows[i], rows[best] = rows[best], rows[i]
    return rows