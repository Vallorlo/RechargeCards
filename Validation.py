from random import seed,random
from datetime import datetime
def ValidateType(number):
    if (number in range(4608,4809) or number in range(8216,8417) or number in range(2103,2504) or number in range(7916,8216) or
            number in range(9018,9319)or number in range(1201,1802)):
        return 5
    elif (number in range(6112,6411) or number in range(9720,10000) or number in range(5410,5711) or number in range(3907,4308) or
            number in range(8417,9018)):
        return 10
    elif (number in range(6412,6613) or number in range(2504,2803) or number in range(3606,3907) or number in range(5711,6112) or
            number in range(4809,5409)):
        return 20
    elif (number in range(2804,3005) or number in range(4308,4608) or number in range(7214,7515) or number in range(9319,9720) or
            number in range(6613,7214)):
        return 50
    elif (number in range(1000,1201) or number in range(1802,2103) or number in range(7515,7916) or number in range(3005,3606)):
        return 100
    else: return "InvalidType"


def ValidateSerial(Number):
    serial_seeds =  [8975651, 56542, 8456, 3521, 179891, 649098, 270121, 372297, 493828, 192263,
           249349, 389020, 23253, 162972, 48237, 33569, 34403, 306130, 465465, 4848,
           132, 98432, 9312675, 329, 595, 47446, 6165, 956, 297, 32163, 189, 465, 198, 4654,
           984651, 984, 651, 98416, 981, 19423, 24237, 54, 541, 21, 84]
    if not isinstance(Number, int):
        Number = 0000000000000
    for i in range(len(serial_seeds)):
        typeNumber = Number // 100000000
        serial = Number % 100000000
        if ValidateType(typeNumber) == 5:
            serial_seed = serial_seeds[i] * 5 * typeNumber
            seed(serial_seed)
            list = [int(random()*100000000) for _ in range(100000)]
            if serial in list:
                return 5,typeNumber,serial
        elif ValidateType(typeNumber) == 10:
            serial_seed = serial_seeds[i] * 10 * typeNumber
            seed(serial_seed)
            list = [int(random()*100000000) for _ in range(100000)]
            if serial in list:
                return 10,typeNumber,serial
        elif ValidateType(typeNumber) == 20:
            serial_seed = serial_seeds[i] * 20 * typeNumber
            seed(serial_seed)
            list = [int(random()*100000000) for _ in range(100000)]
            if serial in list:
                return 20,typeNumber,serial
        elif ValidateType(typeNumber) == 50:
            serial_seed = serial_seeds[i] * 50 * typeNumber
            seed(serial_seed)
            list = [int(random()*100000000) for _ in range(100000)]
            if serial in list:
                return 50,typeNumber,serial
        elif ValidateType(typeNumber) == 100:
            serial_seed = serial_seeds[i] * 100 * typeNumber
            seed(serial_seed)
            list = [int(random()*100000000) for _ in range(100000)]
            if serial in list:
                return 100,typeNumber,serial
    else: return "Invalid serial"


def ValidateExpirationDate(Recharge_Number):
    Recharge_Number = str(Recharge_Number)
    time_constant = ValidateSerial(int(Recharge_Number[:12]))

    if time_constant == "Invalid serial":
        return "Invalid serial"

    # Extract month and day from the Recharge_Number
    month = (int(Recharge_Number[12:14]) - time_constant[1]) % 99
    day = (int(Recharge_Number[14:]) - time_constant[2]) % 99
    # Get the current date
    current_date = datetime.now()
    current_month = current_date.month
    current_day = current_date.day

    if current_month > month or (current_month == month and current_day >= day):
        return 1
    else:
        return 0

