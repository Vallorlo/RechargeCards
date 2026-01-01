import tkinter as tk
from tkinter import messagebox


class RechargeGenerator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Recharge Number Generator")
        self.root.geometry("400x300")  # Set initial window size

        self.type_var = tk.StringVar(self.root)
        self.type_var.set("5")  # Default type

        self.recharge_numbers, self.index = self.load_numbers()

        self.type_label = tk.Label(self.root, text="Select Type:", font=("Arial", 14))
        self.type_label.pack()

        self.type_menu = tk.OptionMenu(self.root, self.type_var, "5", "10", "20", "50", "100", command=self.update_numbers)
        self.type_menu.pack()

        self.generated_number_label = tk.Label(self.root, text="Generated Number:", font=("Arial", 14))
        self.generated_number_label.pack()

        self.generated_number_text = tk.Text(self.root, height=2, width=20, font=("Arial", 16))
        self.generated_number_text.pack()

        self.generate_button = tk.Button(self.root, text="Generate", command=self.generate_number, font=("Arial", 14))
        self.generate_button.pack()

        self.root.mainloop()

    def load_numbers(self):
        type_value = self.type_var.get()
        filename = f"src/Recharge_Number{type_value}.txt"

        try:
            with open(filename, "r") as file:
                index = int(file.readline().strip())  # Read and convert the index from the file
                numbers = [line.strip() for line in file.readlines() if line.strip()]
                return numbers, index
        except FileNotFoundError:
            messagebox.showerror("File Error", f"{filename} not found. Please make sure the file exists.")
            self.root.destroy()
            exit()

    def update_numbers(self, *args):
        self.recharge_numbers, self.index = self.load_numbers()

    def generate_number(self):
        if self.index < len(self.recharge_numbers):
            number = self.recharge_numbers[self.index]
            self.index += 1

            # Update the index in the file
            type_value = self.type_var.get()
            filename = f"src/Recharge_Number{type_value}.txt"
            with open(filename, "r") as file:
                lines = file.readlines()

            lines[0] = str(self.index) + "\n"

            with open(filename, "w") as file:
                file.writelines(lines)

            # Display the generated number in the text box
            self.generated_number_text.delete("1.0", tk.END)
            self.generated_number_text.insert(tk.END, number)

        else:
            messagebox.showinfo("End of Numbers", "No more numbers left.")


if __name__ == "__main__":
    RechargeGenerator()
