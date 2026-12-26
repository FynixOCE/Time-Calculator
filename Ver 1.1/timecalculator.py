#############
# VERSION 1.1
#############

def get_amount(unit):
    while True:
        try:
            amount = float(input(f"How many {unit}? "))
            if amount >= 0:
                return amount
            print("Please enter a positive number")
        except ValueError:
            print("Please enter a number")

def get_hours():
    return get_amount("hours")

def get_days():
    return get_amount("days")

def get_weeks():
    return get_amount("weeks")

def time_calculator():
    print("1: Hours to days")
    print("2: Hours to weeks")
    print("3: Days to hours")
    print("4: Days to weeks")
    print("5: Weeks to hours")
    print("6: Weeks to days")

    format = input("")

    if format == "1":
        hours = get_hours()
        answer = hours / 24
        print(answer)
    
    elif format == "2":
        hours = get_hours()
        answer = hours / 168
        print(answer)
        
    elif format == "3":
        days = get_days()
        answer = days * 24
        print(answer)
        
    elif format == "4":
        days = get_days()
        answer = days / 7
        print(answer)
        
    elif format == "5":
        weeks = get_weeks()
        answer = weeks * 168
        print(answer)
        
    elif format == "6":
        weeks = get_weeks()
        answer = weeks * 7
        print(answer)
    
    else:
        print("Invalid operation")
        time_calculator()

time_calculator()
