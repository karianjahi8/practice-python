#5. A boda boda trip costs KES 150. Work out the cost of 3 trips.
print(150 * 3)
#6. Four friends share a KES 2,350 bill. Print each person's share using /, then //. Use % to find the shillings left over.
print(2350 / 4)
print(2350 // 4)
print(2350 % 4)
#7. A hotel packs 47 chapatis in bags of 6. How many full bags are there, and how many chapatis are left over?
print(47 // 6)
print(47 % 6)
#8. You save KES 1,000 at 10% interest a year. Use ** to work out the amount after 3 years, then round it to 2 decimal places.
principal = 1000
rate = 10
time = 3

amount = principal * (1 + rate / 100) ** time

print("Final amount: KES", round(amount, 2))
#9. A class lasts 135 minutes. Convert this to hours and minutes using // and %.
print(135 //60)
print(135 % 60)
#10. Predict the result first, then run it: 10 + 4 * 2 ** 2 and (10 + 4) * 2 ** 2. Explain the difference in a comment.
10 + 4 * 2 ** 2
(10 + 4) * 2 ** 2
#the first one gave 26 and the second gave 56 because the second one has a baracket on the expression .

#11. name = " kAMAU wanjiru ". Clean it to Kamau Wanjiru using .strip() and .title(). Print its length before and after cleaning.
name = " kAMAU wanjiru "
len(name)
clean_name = name.strip().title()
len(clean_name)
#12. email = "Amina.Otieno@LuxDevHQ.com"
#Convert it to lowercase.
#Check whether it ends with .com.
#Use .find("@") and slicing to print only the username.
email = "Amina.Otieno@LuxDevHQ.com"
email = email.lower()
print("Email:", email)
print("Ends with .com:", email.endswith(".com"))
username = email[:email.find("@")]

print("Username:", username)
#13. sentence = "python is fun and python is powerful"
#Count how many times python appears.
#Replace python with Python.
#Split the sentence into words and print how many words there are.
sentence = "python is fun and python is powerful"
print(sentence.count("python"))
print(sentence.replace("python", "Python"))
print(sentence.split())
print("Number of words:", len(sentence.split()))
#14. phone = "0712 345 678". Remove the spaces, check that it is all digits with .isdigit(), then change it to the format +254712345678.
phone = "0712 345 678"
phone = phone.replace(" ", "")
print(phone.isdigit())
new_phone = "+254" + phone[1:]
print("International format:", new_phone)
#15. Join ["data", "engineering", "cohort", "9"] into data-engineering-cohort-9
words = ["data", "engineering", "cohort", "9"]
print("-".join(words))

#16. Extract the transaction code.
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
code = message.split(" ")[0]

print("Transaction code:", code)
#17. Extract the amount sent and convert it to a number. You'll need to remove the comma.
amount = "1,250.00"
amount = float(amount.replace(",", ""))
print("Amount sent: KES", amount)

#18. Extract the recipient's name and print it in title case: John Kamau.
recipient = message.split(" sent to ")[1].split(" 07")[0]

print("Recipient:", recipient.title())
#19. Extract the new balance and the transaction cost as numbers.
balance = "3,480.50"
cost = "13.00."
balance = float(balance.replace(",", ""))
cost = float(cost.replace(",", "").rstrip("."))
print("New balance: KES", balance)
print("Transaction cost: KES", cost)
#20. Work out the balance before the transaction (new balance + amount + cost).
previous_balance = balance + amount + cost

print("Previous balance:", previous_balance)
#21. Work out the transaction cost as a percentage of the amount sent, rounded to 2 decimal places.
cost_percentage = (cost / amount) * 100

print("Transaction cost percentage:", cost_percentage)
#22. Print a clean summary using f-strings, for example:
print("======= M-PESA SUMMARY =======")
print("Transaction code:", code)
print("Amount sent: KES", amount)
print("Recipient:", recipient.title())
print("New balance: KES", balance)
print("Transaction cost: KES", cost)

#: Let the user paste any M-Pesa "sent" message with input() and run the same summary on it.
mpesa_message = input("Paste your M-Pesa message here: ")
print(mpesa_message)