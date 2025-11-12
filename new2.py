#tip and bill calc=========================================================================================

# total_amount_str = input("How much is the bill? $")
# tip_percentage = input("How much is he tip? %")

# total_amount = float(total_amount_str)
# tip_p = float(tip_percentage) / 100

# tip = total_amount * tip_p
# total = total_amount + tip

# print(f"${tip} is your tip")
# print(f"${total} is your grand total")


#distance to time converter================================================================================

distance_taken_str = input("Enter the distance in km: ")
speed_str = input("Enter your speed in m/s: ")

distance_taken = float(distance_taken_str) * 1000
speed = float(speed_str)

time_taken = distance_taken / speed 
time_taken_mins = time_taken / 60
time_taken_hrs = time_taken / 3600

print(f"{round(time_taken_mins, 3)} mins")
print(f"{round(time_taken_hrs, 2)} hrs")

