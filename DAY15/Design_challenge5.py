# Given probabilities
P_experienced = 0.60
P_fresher = 0.40

P_clear_given_experienced = 0.70
P_clear_given_fresher = 0.30

# Step 1: Total probability of clearing
P_clear = (P_clear_given_experienced * P_experienced) + \
          (P_clear_given_fresher * P_fresher)

# Step 2: Apply Bayes' Theorem
P_experienced_given_clear = (P_clear_given_experienced * P_experienced) / P_clear

# Output
print("Probability applicant was experienced given they cleared:", P_experienced_given_clear)
print("Percentage:", P_experienced_given_clear * 100, "%")
