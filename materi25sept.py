a = {"apel", "jeruk", "mangga", "ceri", "durian"}
print(a)

a = {"apel", "jeruk", "mangga", "ceri", "durian","apel"}
print(a)

print(len(a))

a = {"apel", 20, True, "durian", 8, 7}
print(a)

setA = {"apel", "jeruk", "ceri", "durian"}

for item in setA:
    print(item)

print("jeruk" in setA)
print("pisang" in setA)

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry"}
c = {"alpukat", "coklat"}

a.add("semangka")
a.update(a)
print(a)

a.intersection_update(b)
print(a)

c.intersection_update(b)
print(c)

a.symmetric_difference_update(b)
print(a)

c = a.symmetric_difference(b)
print(c)

a = {"apel", "jeruk", "ceri", "durian"}
b = {"strawberry", "blueberry"}

a.update(b)
print(a)

a.update(b)
print(a)

a.pop()
print(a)

a.clear()
print(a)
