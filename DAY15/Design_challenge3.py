# Given data
P_M1 = 0.50
P_M2 = 0.30
P_M3 = 0.20

P_D_given_M1 = 0.02
P_D_given_M2 = 0.03
P_D_given_M3 = 0.05

# Step 1: Total probability of defective product
P_D = (P_D_given_M1 * P_M1) + \
      (P_D_given_M2 * P_M2) + \
      (P_D_given_M3 * P_M3)

# Step 2: Bayes Theorem for M3
P_M3_given_D = (P_D_given_M3 * P_M3) / P_D

# Output
print("Probability product was produced by M3 given it is defective:", P_M3_given_D)
print("Percentage:", P_M3_given_D * 100, "%")

