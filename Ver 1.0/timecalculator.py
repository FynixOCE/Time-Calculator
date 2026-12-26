#############
# VERSION 1.0
#############

# Gets the amount of hours
def get_hours():
    hours = int(input("How many hours? "))
    return hours

# Gets the amount of days
def get_days():
    days = int(input("How many days? "))
    return days

# Gets the amount of weeks
def get_weeks():
    weeks = int(input("How many weeks? "))
    return weeks

def time_calculator():
    # Gets user input for their chosen conversion
    print("1: Hours to days")
    print("2: Hours to weeks")
    print("3: Days to hours")
    print("4: Days to weeks")
    print("5: Weeks to hours")
    print("6: Weeks to days")

    format = input("")

    # Converts hours to days
    if format == "1":
        hours = get_hours()
        answer = hours / 24
        print(answer)

    # Converts hours to weeks
    elif format == "2":
        hours = get_hours()
        answer = hours / 168
        print(answer)
    
    # Converts days to hours
    elif format == "3":
        days = get_days()
        answer = days * 24
        print(answer)

    # Converts days to weeks
    elif format == "4":
        days = get_days()
        answer = days / 7
        print(answer)

    # Converts weeks to hours
    elif format == "5":
        answer = weeks * 168
        print(answer)
    
    # Converts weeks to days
    elif format == "6":
        weeks = get_weeks()
        answer = weeks * 7
        print(answer)

    # If user inputted invalid conversion, restarts the program
    else:
        print("Invalid Operation")
        time_calculator()

time_calculator()
