import numpy as np

def solve_vdw_cubic(P, T, a, b, R=8.314):
    """
    Calcule les volumes molaires (Vm) en résolvant l'équation cubique 
    de Van der Waals pour une mole de gaz.

    L'équation est de la forme: A*Vm^3 + B*Vm^2 + C*Vm + D = 0, 
    où A=1.
    
    L'équation de Van der Waals réarrangée est:
    Vm^3 - (b + RT/P)Vm^2 + (a/P)Vm - (ab/P) = 0
    
    Paramètres:
    - P (float): Pression en Pa (Pascals).
    - T (float): Température en K (Kelvin).
    - a (float): Constante 'a' de Van der Waals (Pa*m^6/mol^2).
    - b (float): Constante 'b' de Van der Waals (m^3/mol).
    - R (float): Constante des gaz parfaits (J/(mol*K)), par défaut 8.314.
    
    Retourne:
    - numpy.ndarray: Les trois racines (solutions pour Vm), dont une seule 
                     ou trois peuvent être physiquement significatives (réelles et positives).
    """
    
    # Coefficients de l'équation cubique Vm^3 + B*Vm^2 + C*Vm + D = 0
    # A = 1
    B = - (b + (R * T) / P)
    C = a / P
    D = - (a * b) / P
    
    # Les coefficients sont dans l'ordre décroissant de puissance
    coefficients = [1, B, C, D]
    
    # Utiliser numpy.roots pour trouver les racines
    roots = np.roots(coefficients)
    
    return roots

# --- Exemple d'utilisation (pour le CO2 à 300 K et 10 MPa) ---

# Valeurs des constantes de Van der Waals pour le CO2 (approximation):
# a ≈ 0.364 Pa*m^6/mol^2
# b ≈ 4.267 x 10^-5 m^3/mol
# R = 8.314 J/(mol*K)

P_example = 10_000_000  # Pression = 10 MPa = 10,000,000 Pa
T_example = 300.0        # Température = 300 K
a_CO2 = 0.364
b_CO2 = 4.267e-5

# Calcul des volumes molaires
vm_solutions = solve_vdw_cubic(P_example, T_example, a_CO2, b_CO2)

print(f"Pression (P): {P_example / 1e6} MPa")
print(f"Température (T): {T_example} K")
print("\n--- Solutions pour le Volume Molaire (Vm) ---")
print(vm_solutions)

# Interprétation des solutions :
print("\n--- Interprétation ---")
# On ne garde que les solutions réelles et positives.
real_positive_solutions = [root.real for root in vm_solutions if np.isreal(root) and root.real > 0]

if len(real_positive_solutions) == 1:
    print(f"Une seule solution réelle et positive trouvée (phase gazeuse ou liquide) : {real_positive_solutions[0]:.6f} m^3/mol")
elif len(real_positive_solutions) == 3:
    print(f"Trois solutions réelles et positives trouvées (coexistence de phase) :")
    print(f"   Plus grand Vm (Gaz) : {max(real_positive_solutions):.6f} m^3/mol")
    print(f"   Plus petit Vm (Liquide) : {min(real_positive_solutions):.6f} m^3/mol")
    print("   Le volume intermédiaire est une racine mathématique mais n'a pas de signification physique stable.")
else:
    print("Aucune solution réelle et positive trouvée, ou solutions complexes non physiques.")