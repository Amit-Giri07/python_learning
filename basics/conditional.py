# is_citizen = True
# age = 25

# if is_citizen and age >= 26:
#     print('You are edigible for vote.')
# else:
#     print('You are not edigible for vote' )

# age = 10
# employee = True
 
# print(employee or age)
distance_mi = 7
int(distance_mi)
is_raining = True
has_bike = False
has_car = False
has_ride_share_app = True

if distance_mi <= 1 and is_raining == False:
    print('True')
else:
    print('False')

if distance_mi > 1 and distance_mi <=6:
    print('True')
elif has_bike == True and is_raining == False:
    print('True')
else:
    print('False')

if distance_mi > 6 and has_car == True or has_ride_share_app == True:
    print('True')
else:
    print('False')