# Given probabilities
p_spam = 0.30
p_not_spam = 0.70

p_offer_given_spam = 0.80
p_offer_given_not_spam = 0.20

# Step 1: Total probability of "Offer"
p_offer = (p_offer_given_spam * p_spam) + \
          (p_offer_given_not_spam * p_not_spam)

# Step 2: Bayes theorem
p_spam_given_offer = (p_offer_given_spam * p_spam) / p_offer

# Print results
print("P(Offer) =", round(p_offer, 4))
print("P(Spam | Offer) =", round(p_spam_given_offer, 4))
print("P(Spam | Offer) in percentage =", round(p_spam_given_offer * 100, 2), "%")