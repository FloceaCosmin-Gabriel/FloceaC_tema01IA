from scipy.spatial import distance

def manhattan_manual(v1, v2):
    """
    Calculează distanța Manhattan dintre doi vectori în mod manual.
    
    Args:
        v1 (list): Primul vector de numere.
        v2 (list): Al doilea vector de numere.
        
    Returns:
        float: Suma diferențelor absolute.
    """
    return sum(abs(a - b) for a, b in zip(v1, v2))

def manhattan_scipy(v1, v2):
    """
    Calculează distanța Manhattan folosind funcția cityblock din scipy.
    """
    return distance.cityblock(v1, v2)