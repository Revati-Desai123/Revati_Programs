# and
# or
# not
high_income = True
good_credit = True
Student = False

if high_income and good_credit :
    print("Eligible")
if Student or not good_credit :
    print("not eligible")
else : 
    print("You are on hold")

# if (high_income or good_credit) and not Student :
#   print("Eligible")