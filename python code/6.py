s={1,2,3,4}

s.add(5)
print(s)

s2={3,4,5,6}

print("Union:",s.union(s2))
print("Intersection:",s.intersection(s2))
print("Difference:",s.difference(s2))

print("Subset:",s.issubset(s2))
print("Superset:",s.issuperset(s2))
print("Disjoint:",s.isdisjoint(s2))

s.copy()
s.clear()