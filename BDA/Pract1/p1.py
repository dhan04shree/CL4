# # Develop a MapReduce program to calculate the frequency of a given word in a given file.

# MAP phase
def mapper(file):
    mapped = []
    for line in file:
        for word in line.split():
            mapped.append((word.lower(), 1))
    return mapped


# REDUCE phase
def reducer(mapped):
    result = {}
    for word, count in mapped:
        if word in result:
            result[word] += count
        else:
            result[word] = count
    return result


# Main
file = open("input.txt", "r")

mapped = mapper(file)
reduced = reducer(mapped)

for word, count in reduced.items():
    print(word, ":", count)