import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk


class RestaurantManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")
        self.root.geometry("1550x800+0+0")

        # Menu Items (Prices in USD)
        self.menuitems = {
            "Cheese Burger": 50,
            "Chicken Pizza": 100,
            "Lucky Meal": 150,
            "French Fries": 30,
            "Coke": 20
        }

        # Exchange Rate
        self.exchange_rate = 82

        # Background
        self.setupbackground()

        # Main Frame
        f1 = ttk.Frame(self.root, padding=20)
        f1.place(relx=0.5, rely=0.5, anchor="center")

        # Heading
        ttk.Label(
            f1,
            text="Restaurant Management System",
            font=("Times New Roman", 24, "bold"),
            foreground="red"
        ).grid(row=0, column=0, columnspan=3, pady=20)

        self.menulabels = {}
        self.menuquantitys = {}

        # Menu Display
        for i, (item, price) in enumerate(self.menuitems.items(), start=1):

            lbl = ttk.Label(
                f1,
                text=f"{item} - ${price:.2f}",
                font=("Times New Roman", 16, "bold"),
                foreground="blue"
            )
            lbl.grid(row=i, column=0, padx=10, pady=10, sticky="w")

            self.menulabels[item] = lbl

            entry = ttk.Entry(f1, width=10, font=("Times New Roman", 16))
            entry.grid(row=i, column=1, padx=10)

            self.menuquantitys[item] = entry

        # Currency Selection
        self.currency = tk.StringVar(value="USD")

        ttk.Label(
            f1,
            text="Select Currency:",
            font=("Times New Roman", 16, "bold")
        ).grid(row=len(self.menuitems)+1, column=0, pady=20)

        currency_dropdown = ttk.Combobox(
            f1,
            textvariable=self.currency,
            values=["USD", "INR"],
            state="readonly",
            width=10
        )

        currency_dropdown.grid(row=len(self.menuitems)+1, column=1)
        currency_dropdown.current(0)

        self.currency.trace_add("write", self.update_menuprices)

        # Place Order Button
        order_button = ttk.Button(
            f1,
            text="Place Order",
            command=self.place_order
        )

        order_button.grid(
            row=len(self.menuitems)+2,
            column=0,
            columnspan=2,
            pady=20
        )

    # ---------------- Background ---------------- #

    def setupbackground(self):
        try:
            image = Image.open("piz.png")
            image = image.resize((1550, 800), Image.Resampling.LANCZOS)
            self.bg_image = ImageTk.PhotoImage(image)

            bg = tk.Label(self.root, image=self.bg_image)
            bg.place(x=0, y=0, relwidth=1, relheight=1)

        except:
            self.root.configure(bg="lightyellow")

    # ---------------- Update Prices ---------------- #

    def update_menuprices(self, *args):

        selected_currency = self.currency.get()

        for item, price in self.menuitems.items():

            if selected_currency == "USD":
                display_price = price
                symbol = "$"
            else:
                display_price = price * self.exchange_rate
                symbol = "₹"

            self.menulabels[item].config(
                text=f"{item} - {symbol}{display_price:.2f}"
            )

    # ---------------- Place Order ---------------- #

    def place_order(self):

        total_amount = 0
        currency = self.currency.get()

        symbol = "$" if currency == "USD" else "₹"

        order_summary = "Order Summary\n\n"

        for item, price in self.menuitems.items():

            qty = self.menuquantitys[item].get().strip()

            if qty == "":
                continue

            if not qty.isdigit():
                messagebox.showerror(
                    "Invalid Input",
                    f"Please enter a valid quantity for {item}."
                )
                return

            qty = int(qty)

            if currency == "USD":
                amount = price * qty
            else:
                amount = price * qty * self.exchange_rate

            total_amount += amount

            order_summary += f"{item} x {qty} = {symbol}{amount:.2f}\n"

        order_summary += "\n-------------------------\n"
        order_summary += f"Total = {symbol}{total_amount:.2f}"

        messagebox.showinfo("Order Placed", order_summary)


# ---------------- Main ---------------- #

if __name__ == "__main__":

    root = tk.Tk()

    app = RestaurantManagementSystem(root)

    root.mainloop()