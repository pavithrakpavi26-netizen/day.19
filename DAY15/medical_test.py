# Given values
population = 10000

p_disease = 0.02
p_no_disease = 1 - p_disease

p_positive_given_disease = 0.95
p_positive_given_no_disease = 0.05

# Bayes theorem calculation

# Step 1: Total probability of positive
p_positive = (p_positive_given_disease * p_disease) + \
             (p_positive_given_no_disease * p_no_disease)

# Step 2: Bayes theorem
p_disease_given_positive = (p_positive_given_disease * p_disease) / p_positive

# Print output
print("P(Positive) =", round(p_positive, 4))
print("P(Disease | Positive) =", round(p_disease_given_positive, 4))
print("P(Disease | Positive) in percentage =", round(p_disease_given_positive * 100, 2), "%")
