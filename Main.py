import tkinter as tk
from Validation import ValidateType, ValidateSerial, ValidateExpirationDate

def charge_card():
    try:
        card_number = int(entry_card.get())
    except ValueError:
        label_status.config(text="Invalid card number")
        return

    cardtype = int(str(card_number)[:4])
    cardserial = int(str(card_number)[:12])
    card_type = ValidateType(cardtype)

    if card_type != "InvalidType" and len(str(card_number)) == 16:
        if ValidateSerial(cardserial) != "Invalid serial":
            if ValidateExpirationDate(card_number) != 0:
                if not is_card_used(card_number):
                    current_balance_text = label_balance.cget("text").split(":")[1].strip()
                    current_balance = int(current_balance_text) + card_type

                    label_balance.config(text=f"Balance: {current_balance}")

                    with open("Account.txt", "w") as file:
                        file.write(f"Account_name = {account_name}\n")
                        file.write(f"Balance = {current_balance}\n")

                    register_card(card_number)

                    label_status.config(text=f"Balance increased by: {card_type}")
                else:
                    label_status.config(text="Card has been used before")
            else:
                label_status.config(text="Expired card")
        else:
            label_status.config(text="Invalid card")
    else:
        label_status.config(text="Invalid card")


def is_card_used(card_number):
    with open("charged_cards.txt", "r") as file:
        charged_cards = [line.strip() for line in file]

    return str(card_number) in charged_cards

def register_card(card_number):
    with open("charged_cards.txt", "a") as file:
        file.write(f"{card_number}\n")

with open("Account.txt", "r") as file:
    lines = file.readlines()

account_name = lines[0].split("=")[1].strip()
initial_balance = int(lines[1].split("=")[1].strip())

root = tk.Tk()
root.title("Recharge Cards")

font = ("Helvetica", 18)

label_account = tk.Label(root, text=f"Account Name: {account_name}", font=font)
label_account.pack()

label_balance = tk.Label(root, text=f"Balance: {initial_balance}", font=font)
label_balance.pack()

label_status = tk.Label(root, text="", font=font)
label_status.pack()

entry_card = tk.Entry(root, width=30, font=font)
entry_card.pack()

button_submit = tk.Button(root, text="Submit", command=charge_card, font=font)
button_submit.pack()

root.mainloop()
