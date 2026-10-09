print("===Smart school day planner===")
print("Answer three questions and I will plan your day!")
day=input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather=input("What is the weather like? (sunny, rainy, , cloudy): ").strip().lower()
homework=input("Do you have homework? (yes/no): ").strip().lower()
print("===Your school day plan===",day)
print("-"*35)
if day in ["Saturday", "Sunday"]:
    print("It's the weekend! Enjoy your day off!")
elif day=="Monday":
    print("It's Monday! Time to start the week strong!")
elif day=="Friday":
    print("It's Friday! The weekend is almost here!")
elif day in ["Tuesday", "Wednesday", "Thursday"]:
    print("It's a regular school day. Stay focused and do your best!")
else:
    print("Invalid day input. Please enter a valid day of the week.")
if weather=="sunny" and homework=="yes":
    print("It's sunny outside! You can enjoy some outdoor activities after finishing your homework.")                               
if weather=="rainy" or weather=="cloudy":
    print("The weather is not ideal for outdoor activities. Focus on your homework and indoor tasks.")
if not homework=="yes":
    print("You have homework to complete. Make sure to manage your time effectively and finish it before relaxing.")
if weather=="rainy" and not (homework=="yes"):
    print("It's rainy outside, but you have no homework! You can relax and enjoy indoor activities.")
elif weather=="sunny" and not (day in ["Saturday", "Sunday"]):
    print("It's sunny outside, but you have school today. Make sure to stay focused and complete your tasks before enjoying the sunshine.")
else:
    print("Have a great day at school! Remember to stay positive and make the most of your time.")
print("Plan completed! Have a wonderful day!")