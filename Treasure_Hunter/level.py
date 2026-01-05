# Завантаження рівня з текстового файлу у вигляді матриці

def load_level(filename: str) -> list[list[int]]:
    matrix = []
    with open(filename, "r") as file:
        for line in file:
            matrix.append([int(c) for c in line.strip()])
    return matrix
