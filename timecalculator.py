def get_hours():
    hours = int(input("How many hours? "))
    return hours

def get_days():
    days = int(input("How many days? "))
    return days

def get_weeks():
    weeks = int(input("How many weeks? "))
    return weeks

def time_calculator():
    print("1: Hours to days")
    print("2: Hours to weeks")
    print("3: Days to hours")
    print("4: Days to weeks")
    print("5: Weeks to hours")
    print("6: Weeks to days")

    format = input("")

    if format == "1": # Hours -> Days
        hours = get_hours()
        answer = hours / 24
        print(answer)

    elif format == "2": # Hours -> Weeks
        hours = get_hours()
        answer = hours / 168
        print(answer)
    
    elif format == "3": # Days -> Hours
        days = get_days()
        answer = days * 24
        print(answer)

    elif format == "4": # Days -> Weeks
        days = get_days()
        answer = days / 7
        print(answer)

    elif format == "5": # Weeks -> Hours
        weeks = get_weeks()
        answer = weeks * 168
        print(answer)
    
    elif format == "6": # Weeks -> Days
        weeks = get_weeks()
        answer = weeks * 7
        print(answer)

    else:
        print("Invalid Operation")
        time_calculator()

time_calculator()