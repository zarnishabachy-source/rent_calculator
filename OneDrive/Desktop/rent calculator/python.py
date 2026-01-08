##inputs we neend form the user
#total rent 
#total food ordered for snacks
#electricity bill
#electricity per unit in area
#persons living in room

##output
# total amount you have to pay is

rent=int(input("enter your hostel/flat rent ="))
food=int(input("enter the amount of food u pay ="))
electricity_spend=int(input("enter the total of electricity spend="))
charge_per_unit=int(input("enter the charge per unit="))
persons=int(input("enter no of persons living  in room ="))

total_bill=electricity_spend*charge_per_unit
output=(rent+food+total_bill)/persons

print("each person will pay=",output)