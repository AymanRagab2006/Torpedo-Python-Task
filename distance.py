def dist(points):
    mx = max(points)
    mn = min(points)
    return mx-mn

ls = [10, 4, 1, 4, 2, 8]
print(dist(ls))  # Output: 9