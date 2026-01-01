from Rechargecards import RechargeNumber
from Checkdup import remove_duplicates
def generateNumber5(n):
    Recharge = RechargeNumber()
    count = 0
    Recharge_Numbers5 = []
    Recharge_Numbers5.append("0")
    for i in range(n):
        print(count)
        number = Recharge.typeNumbers(5)
        number = Recharge.serialNumbers(number)
        number = Recharge.ExpirationNumbers(number)
        Recharge_Numbers5.append(str(number))
        count += 1

    Recharge_Numbers5.append("                                                      ")
    with open("Recharge_Number5.txt", "w") as file:
        file.write("\n".join(Recharge_Numbers5))
def generateNumber10(n):
    Recharge = RechargeNumber()
    count = 0
    Recharge_Numbers10 = []
    Recharge_Numbers10.append("                TYPE 10                                 ")
    for i in range(n):
        print(count)
        number = Recharge.typeNumbers(10)
        number = Recharge.serialNumbers(number)
        number = Recharge.ExpirationNumbers(number)
        Recharge_Numbers10.append(str(number))
        count += 1
    Recharge_Numbers10.append("                                                      ")
    with open("Recharge_Number10.txt", "w") as file:
        file.write("\n".join(Recharge_Numbers10))
def generateNumber20(n):
    Recharge = RechargeNumber()
    Recharge_Numbers20 = []
    count = 0
    Recharge_Numbers20.append("                TYPE 20                               ")
    for i in range(n):
        print(count)
        number = Recharge.typeNumbers(20)
        number = Recharge.serialNumbers(number)
        number = Recharge.ExpirationNumbers(number)
        Recharge_Numbers20.append(str(number))
        count += 1
    Recharge_Numbers20.append("                                                      ")
    with open("Recharge_Number20.txt", "w") as file:
        file.write("\n".join(Recharge_Numbers20))
def generateNumber50(n):
    Recharge = RechargeNumber()
    Recharge_Numbers50 = []
    count = 0
    Recharge_Numbers50.append("                TYPE 50                               ")
    for i in range(n):
        print(count)
        number = Recharge.typeNumbers(50)
        number = Recharge.serialNumbers(number)
        number = Recharge.ExpirationNumbers(number)
        Recharge_Numbers50.append(str(number))
        count += 1
    Recharge_Numbers50.append("                                                      ")
    with open("Recharge_Number50.txt", "w") as file:
        file.write("\n".join(Recharge_Numbers50))
def generateNumber100(n):
    Recharge = RechargeNumber()
    Recharge_Numbers100 = []
    count = 0
    Recharge_Numbers100.append("                TYPE 100                                 ")
    for i in range(n):
        print(count)
        number = Recharge.typeNumbers(100)
        number = Recharge.serialNumbers(number)
        number = Recharge.ExpirationNumbers(number)
        Recharge_Numbers100.append(str(number))
        count += 1
    Recharge_Numbers100.append("                                                      ")
    with open("Recharge_Number100.txt", "w") as file:
        file.write("\n".join(Recharge_Numbers100))


generateNumber10(2000)
generateNumber20(2000)
generateNumber50(2000)
generateNumber100(2000)


remove_duplicates('Recharge_Number5.txt')
remove_duplicates('Recharge_Number10.txt')
remove_duplicates('Recharge_Number20.txt')
remove_duplicates('Recharge_Number50.txt')
remove_duplicates('Recharge_Number100.txt')