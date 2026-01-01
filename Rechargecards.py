
from random import random, choice ,seed,randint,choices
from Validation import ValidateType,ValidateSerial, ValidateExpirationDate
from datetime import datetime

class RechargeNumber():
    def __init__(self):
        self.seeds = [4551,2312,3213,4231]
        self.Seed = choice(self.seeds)
        seed(self.Seed)
        self.count = 0
        self.seed_index = 0
        self.generated_serials =[]
    @staticmethod
    def typeNumbers(Type):
        if Type == 5:
            Number = choice([randint(4608,4808),randint(8216,8416),randint(2103,2503),randint(7916,8215),
                            randint(1201,1801)])
            return Number
        if Type == 10:
            Number = choice([randint(6112, 6411), randint(9720, 9999), randint(5410, 5710), randint(8417, 9017),
                    randint(3907,4307)])
            return Number

        if Type == 20:
            Number = choice([randint(6412, 6612), randint(2504, 2803), randint(3606, 3906), randint(5711, 6111),
                            randint(4809, 5409)])
            return Number

        if Type == 50:
            Number = choice([randint(2804, 3004), randint(4308, 4607), randint(7214, 7514), randint(9319, 9719),
                            randint(6613, 7213)])
            return Number

        if Type == 100:
            Number = choice([randint(1000, 1200), randint(1800, 2102), randint(7515, 7915), randint(3005, 3605)])
            return Number
        else: return 0

    def serialNumbers(self,typeNumber):
        serial_seeds = [8975651, 56542, 8456, 3521, 179891, 649098, 270121, 372297, 493828, 192263,
           249349, 389020, 23253, 162972, 48237, 33569, 34403, 306130, 465465, 4848,
           132, 98432, 9312675, 329, 595, 47446, 6165, 956, 297, 32163, 189, 465, 198, 4654,
           984651, 984, 651, 98416, 981, 19423, 24237, 54, 541, 21, 84]
        self.count+=1
        if self.count == 50:
            self.seed_index +=1
            self.count = 0
            if self.seed_index == len(serial_seeds):
                self.seed_index = 0
        if ValidateType(typeNumber) == 5:
            serial_seed = serial_seeds[self.seed_index] * 5 * typeNumber
            seed(serial_seed)
            serial = int(random()*100000000)

            while len(str(serial)) < 8:
                serial = int(random() * 100000000)

            if int(str(typeNumber)+str(serial)) in self.generated_serials:
                RechargeNumber.serialNumbers(self, typeNumber)
            else : self.generated_serials.append(int(str(typeNumber)+str(serial)))
            return int(str(typeNumber)+str(serial))
        elif ValidateType(typeNumber) == 10:
            serial_seed = serial_seeds[self.seed_index] * 10 * typeNumber
            seed(serial_seed)
            serial = int(random()*100000000)

            while len(str(serial)) < 8:
                serial = int(random() * 100000000)

            if int(str(typeNumber)+str(serial)) in self.generated_serials:
                RechargeNumber.serialNumbers(self, typeNumber)
            else : self.generated_serials.append(int(str(typeNumber)+str(serial)))
            return int(str(typeNumber)+str(serial))
        elif ValidateType(typeNumber) == 20:
            serial_seed = serial_seeds[self.seed_index] * 20 * typeNumber
            seed(serial_seed)
            serial = int(random()*100000000)

            while len(str(serial)) < 8:
                serial = int(random() * 100000000)

            if int(str(typeNumber)+str(serial)) in self.generated_serials:
                RechargeNumber.serialNumbers(self, typeNumber)
            else : self.generated_serials.append(int(str(typeNumber)+str(serial)))
            return int(str(typeNumber)+str(serial))
        elif ValidateType(typeNumber) == 50:
            serial_seed = serial_seeds[self.seed_index] * 50 * typeNumber
            seed(serial_seed)
            serial = int(random()*100000000)

            while len(str(serial)) < 8:
                serial = int(random() * 100000000)

            if int(str(typeNumber)+str(serial)) in self.generated_serials:
                RechargeNumber.serialNumbers(self, typeNumber)
            else : self.generated_serials.append(int(str(typeNumber)+str(serial)))
            return int(str(typeNumber)+str(serial))
        elif ValidateType(typeNumber) == 100:
            serial_seed = serial_seeds[self.seed_index] * 100 * typeNumber
            seed(serial_seed)
            serial = int(random()*100000000)

            while len(str(serial)) < 8:
                serial = int(random() * 100000000)

            if int(str(typeNumber)+str(serial)) in self.generated_serials:
                RechargeNumber.serialNumbers(self, typeNumber)
            else : self.generated_serials.append(int(str(typeNumber)+str(serial)))
            return int(str(typeNumber)+str(serial))
        else: return "Invalid typeNumber"
    @staticmethod
    def ExpirationNumbers(serialNumber):
        time_constant = ValidateSerial(serialNumber)
        if time_constant == "Invalid serial":
            return 0000000000000000
        serialNumber = str(serialNumber)
        current_date = datetime.now()
        day = (current_date.day + time_constant[2]) % 99
        month = (current_date.month + time_constant[1]) % 99
        day_str = str(day).zfill(2)
        month_str = str(month).zfill(2)

        modified_serial = serialNumber + month_str + day_str
        return int(modified_serial)