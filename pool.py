print("=== Swimming Pool Entry Checker ===")
age=int(input("how old are you? "))
can_swim=input("Can you swim 25 meters? (yes/no): ").strip().lower()
adult_here=input("Is an adult with you? (yes/no): ").strip().lower()
print()
print("=== Entry Result ===")
print("-"*32)
if age < 4:
    print("Age group  : Toddler")
elif age < 12:
    print("Age group  : Child")
elif age < 18:
    print("Age group  : teen")
else:
    print("Age group  : Adult")
if can_swim=="yes" and adult_here=="yes":
    print("Deep pool  : Allowed-You can swim in the deep pool with an adult present.")
if age < 12 or can_swim=="no":
    print("Shallow end : Allowed-You can swim in the shallow end of the pool.")
if not (adult_here=="yes"):
    print("Reminder    : No adult with you- Tell the lifeguard.")