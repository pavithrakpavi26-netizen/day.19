# Given probabilities
P_regular = 0.40
P_irregular = 0.60

P_pass_given_regular = 0.90
P_pass_given_irregular = 0.50

# Step 1: Total probability of passing
P_pass = (P_pass_given_regular * P_regular) + \
         (P_pass_given_irregular * P_irregular)

# Step 2: Apply Bayes' Theorem
P_regular_given_pass = (P_pass_given_regular * P_regular) / P_pass

# Output
print("Probability student was regular given they passed:", P_regular_given_pass)
print("Percentage:", P_regular_given_pass * 100, "%")
