from util.calcule import manhattan_manual, manhattan_scipy

def citeste_vectori(nume_fisier):
    with open(nume_fisier, 'r') as f:
        linii = f.readlines()
        v1 = [float(x) for x in linii[0].split()]
        v2 = [float(x) for x in linii[1].split()]
    return v1, v2

if __name__ == "__main__":
    v1, v2 = citeste_vectori("date.txt")
    
    res_manual = manhattan_manual(v1, v2)
    res_scipy = manhattan_scipy(v1, v2)
    
    print(f"Distanța Manhattan (Manual): {res_manual}")
    print(f"Distanța Manhattan (SciPy): {res_scipy}")