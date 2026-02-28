# Given probabilities
P_R = 0.30          # Probability of Rain
P_T_given_R = 0.60  # Probability of Traffic given Rain
P_T_given_no_R = 0.20  # Probability of Traffic given No Rain

# Complement probability
P_no_R = 1 - P_R

# Total probability of Traffic using Law of Total Probability
P_T = (P_T_given_R * P_R) + (P_T_given_no_R * P_no_R)

# Bayes Theorem
P_R_given_T = (P_T_given_R * P_R) / P_T

# Output
print("Probability that it rained given traffic jam:", P_R_given_T)
print("Percentage:", P_R_given_T * 100, "%")
