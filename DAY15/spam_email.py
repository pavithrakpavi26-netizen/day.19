# Given data
total_emails = 1000
spam_emails = 400
free_emails = 300
spam_and_free = 250

# Calculate probabilities
# P(Spam | Free)
p_spam_given_free = spam_and_free / free_emails

# P(Free | Spam)
p_free_given_spam = spam_and_free / spam_emails

# Print results
print("P(Spam | Free) =", p_spam_given_free)
print("P(Free | Spam) =", p_free_given_spam)