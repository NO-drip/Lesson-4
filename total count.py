print ("This is my counting machine")
amount = int (input("Enter your amount:"))
note_1 = amount//100
remainder = amount%100
note_2 = remainder//50
remainder_2 = note_2%50
note_3 = remainder_2//10
remainder_3 = note_3%10
print ("Number of 100 rupee notes is equal to:",note_1)
print ("Number of 50 rupee notes is equal to:", note_2)
print ("Number of 10 rupee notes is equal to:", note_3)