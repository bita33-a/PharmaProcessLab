
"""
PharmaProcessLab
Pharmaceutical Solution Calculator

Educational calculations for pharmaceutical engineering.
"""

def calculate_mass(concentration, volume):
    """
    Calculate solute mass for a % w/v solution.

    concentration: % w/v (g per 100 mL)
    volume: final volume in mL

    Returns mass in grams.
    """
    if concentration <= 0 or volume <= 0:
        raise ValueError("Concentration and volume must be positive.")

    mass = (concentration * volume) / 100
    return mass


def calculate_dilution(c1, v1, c2):
    """
    Calculate final volume using C1 * V1 = C2 * V2.

    Concentrations must use the same units.
    Volumes must use the same units.
    """
    if c1 <= 0 or v1 <= 0 or c2 <= 0:
        raise ValueError("All values must be positive.")

    if c2 > c1:
        raise ValueError("Final concentration cannot exceed initial concentration.")

    v2 = (c1 * v1) / c2
    return v2


if __name__ == "__main__":

    print("=== PharmaProcessLab ===")
    print("Pharmaceutical Solution Calculator")

    concentration = float(input("Enter concentration (% w/v): "))
    volume = float(input("Enter final volume (mL): "))

    mass = calculate_mass(concentration, volume)

    print(f"Required solute mass: {mass:.3f} g")
