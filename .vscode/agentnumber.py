name=input("enter your name, agent")
gadget=input("enter your gadget name")
agent_number=7
speed_rating=8.5
mission_count=12
height=1.45
card_active=True
print(type(name))
print(type(gadget))
print(type(agent_number))
print(type(speed_rating))
print(type(mission_count))
print(type(height))
print(type(card_active))
agent_number_text=str(agent_number)
mission_count_text=str(mission_count)
speed_rating_text=str(speed_rating)
height_text=str(height)
card_active_text=str(card_active)
print(type(agent_number_text))
print(type(mission_count_text))
print(type(speed_rating_text))
print(type(height_text))
print(type(card_active_text))
first_three=name[0:3]
last_letter=name[-1]
code_name=first_three+last_letter
print("first three letters of your name are",first_three)
print("last letter of your name is",last_letter)
print("secret code of your gadget is",code_name)
reverse_gadget=gadget[::-1]
print("reverse of your gadget name is",reverse_gadget)
badge_line_1="agent name: " + code_name.upper()
badge_line_2="id"+ agent_number_text+"missions"+ mission_count_text
badge_line_3="speed rating: " + speed_rating_text + "height: " + height_text
badge_line_4="secret code: " + card_active_text
print(badge_line_1)
print(badge_line_2)
print(badge_line_3)
print(badge_line_4)
