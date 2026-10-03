import math

# Constants

c = s = math.sqrt(2)/2

F_B = 2
F_D = 5
F_F = 2

#M/A = 0
R_Hy = (F_B * 1 + F_D * 2 + F_F * 3) / 4

#Fy = 0
R_Ay = F_B + F_D + F_F - R_Hy

#Fx=0
R_Ax = 0

#Constants
T_AB = T_AC = T_BC = T_BD = T_BE = T_CE = T_DE = T_DF = T_EF = T_EG = T_FG = T_FH = T_GH = 0

#A
T_AB = -R_Ay / s
T_AC = -(R_Ax + T_AB * c)

#B

T_BE = -(c * T_AB + T_BC + F_B) / c
T_BD = (c * T_AB - c * T_BE)

#C
T_CE = T_AC
T_BC = 0

#D
T_DF = T_BD
T_DE = F_D

#By Symmetry:
T_FH = T_AB
T_GH = T_AC
T_FG = T_BC
T_DF = T_BD
T_EF = T_BE
T_EG = T_CE

results = {
    "AB": T_AB, "AC": T_AC, "BC": T_BC, "BD": T_BD, "BE": T_BE,
    "CE": T_CE, "DE": T_DE, "DF": T_DF, "EF": T_EF, "EG": T_EG,
    "FG": T_FG, "FH": T_FH, "GH": T_GH,
}



#Output:
print("\n")

print("Member Forces:")

for name, T in results.items():
    T = abs(T)
    print(f"{name}:    {T:.4f} kN")

print("\nReaction Forces:")

print(f"R_Ax = {R_Ax:.4f} kN")
print(f"R_Ay = {R_Ay:.4f} kN")
print(f"R_Hy = {R_Hy:.4f} kN")
