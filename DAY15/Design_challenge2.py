# Given probabilities
P_spam = 0.30                 # Probability email is spam
P_not_spam = 0.70             # Probability email is not spam

P_offer_given_spam = 0.80     # Probability of "offer" given spam
P_offer_given_not_spam = 0.10 # Probability of "offer" given not spam

# Total probability of "offer"
P_offer = (P_offer_given_spam * P_spam) + \
          (P_offer_given_not_spam * P_not_spam)

# Bayes Theorem
P_spam_given_offer = (P_offer_given_spam * P_spam) / P_offer

# Output
print("Probability email is spam given it contains 'offer':", P_spam_given_offer)
print("Percentage:", P_spam_given_offer * 100, "%")

