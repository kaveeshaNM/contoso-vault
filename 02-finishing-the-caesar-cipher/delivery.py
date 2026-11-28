DAYS_IN_WEEK = 7

DAY: int= int(input("Day: "))

DAYS_TO_WAIT:int = int(input("Days to wait: "))

Delivery_day = DAY + DAYS_TO_WAIT

if Delivery_day > 7:
    Delivery_day = Delivery_day - DAYS_IN_WEEK

print("Delivery day:" , Delivery_day)