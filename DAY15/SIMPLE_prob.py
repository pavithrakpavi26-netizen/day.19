# Given data
total_people = 100
smokers = 40
cancer = 10
smokers_with_cancer = 8

# Basic probabilities
P_S = smokers / total_people
P_C = cancer / total_people
P_S_and_C = smokers_with_cancer / total_people

# Conditional probability: Cancer given Smoking
P_C_given_S = P_S_and_C / P_S

# Non-smokers
non_smokers = total_people - smokers
cancer_non_smokers = cancer - smokers_with_cancer

# Conditional probability: Cancer given Non-Smoking
P_C_given_non_S = cancer_non_smokers / non_smokers

# Print results
print("P(Smoker) =", P_S)
print("P(Cancer) =", P_C)
print("P(Smoker and Cancer) =", P_S_and_C)
print("P(Cancer | Smoker) =", P_C_given_S)
print("P(Cancer | Non-Smoker) =", P_C_given_non_S)
