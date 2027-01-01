import sqlite3
import random
import re

# Rich library imports
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

console = Console()

# Database connection and table setup
var = sqlite3.connect("new_data.db")
a = var.cursor()

a.execute("""
CREATE TABLE IF NOT EXISTS user (
    name TEXT,
    phno TEXT,
    email TEXT
)
""")
var.commit()


class Dom:
    d = {
        "veg": {
            "Margerita": 129,
            "cheese_and_corn": 169,
            "peppi_paneer": 260,
            "veg_loaded": 210,
            "tomato_tangi": 170
        },
        "non_veg": {
            "pepper_barbeque": 199,
            "non_veg_loaded": 169,
            "chicken_sausage": 200
        },
        "snacks": {
            "garlic_bread": 120,
            "Zingy": 59,
            "c_cheese_balls": 170
        },
        "desserts": {
            "choco_lava": 100,
            "mousse cake": 169
        },
        "drinks": {
            "coke": 90,
            "pepsi": 78,
            "sprite": 50
        }
    }

    def __init__(self):
        self.login_status = False
        self.cart = {}
        self.name = None
        self.phno = None
        self.email = None

        console.print(Panel(
            "[bold yellow]WELCOME TO RESTAURANT MANAGEMENT SYSTEM[/bold yellow]\n\n"
            "[cyan]1.[/cyan] Login\n"
            "[cyan]2.[/cyan] Sign Up\n"
            "[cyan]3.[/cyan] View Customer Database",
            title="RESTAURANT",
            border_style="yellow",
            box=box.DOUBLE
        ))

        while True:
            choice = self.get_int("Enter 1 for Login, 2 for Sign Up or 3 to View Database: ")

            if choice == 1:
                if self.login():
                    self.order()
                break

            elif choice == 2:
                if self.signup():
                    self.order()
                break

            elif choice == 3:
                self.view_database()

            else:
                console.print("[bold red]Invalid choice. Please enter 1 or 2.[/bold red]")

    @staticmethod
    def get_int(prompt):
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                console.print("[bold red]Please enter a valid number.[/bold red]")

    def get_otp(self, destination):
        # Demo only: the OTP is displayed in the terminal.
        # A real application should send it through an SMS/email provider.
        otp = random.randint(1000, 9999)

        console.print(Panel(
            f"[bold cyan]Demo OTP: {otp}[/bold cyan]",
            title="OTP VERIFICATION",
            border_style="cyan"
        ))
        print("OTP generated for:", destination)

        while True:
            user_otp = self.get_int("Enter the OTP: ")
            if otp == user_otp:
                console.print(Panel(
                    "[bold green]OTP VERIFIED SUCCESSFULLY![/bold green]",
                    border_style="green"
                ))
                return True

            console.print("[bold red]Invalid OTP. Please try again.[/bold red]")

    def valid_phno(self, phno):
        phno = str(phno).strip()
        return (
            len(phno) == 10
            and phno.isdigit()
            and phno[0] in "6789"
        )

    def valid_email(self, email):
        email = email.strip()
        return bool(re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", email))

    def check_phno(self, phno):
        result = a.execute(
            "SELECT 1 FROM user WHERE phno = ? LIMIT 1",
            (str(phno).strip(),)
        )
        return result.fetchone() is not None

    def check_email(self, email):
        result = a.execute(
            "SELECT 1 FROM user WHERE LOWER(email) = LOWER(?) LIMIT 1",
            (email.strip(),)
        )
        return result.fetchone() is not None

    def view_database(self):
        """Display registered customers from the SQLite database."""
        result = a.execute(
            "SELECT name, phno, email FROM user ORDER BY name"
        )
        customers = result.fetchall()

        if not customers:
            console.print(Panel(
                "[yellow]No registered customers found.[/yellow]",
                title="CUSTOMER DATABASE",
                border_style="yellow"
            ))
            return

        table = Table(
            title="REGISTERED CUSTOMERS — new_data.db",
            box=box.ROUNDED,
            border_style="cyan"
        )
        table.add_column("No.", justify="center", style="yellow")
        table.add_column("Name", style="green")
        table.add_column("Phone Number", style="cyan")
        table.add_column("Email", style="magenta")

        for index, customer in enumerate(customers, 1):
            table.add_row(
                str(index),
                str(customer[0]),
                str(customer[1]),
                str(customer[2])
            )

        console.print(table)
        console.print(f"[bold green]Total registered customers: {len(customers)}[/bold green]")

    def signup(self):
        console.print(Panel(
            "[bold cyan]CREATE A NEW ACCOUNT[/bold cyan]",
            border_style="cyan"
        ))

        name = input("Enter your name: ").strip()
        while not name:
            console.print("[bold red]Name cannot be empty.[/bold red]")
            name = input("Enter your name: ").strip()

        while True:
            phno = input("Enter your phone number: ").strip()

            if not self.valid_phno(phno):
                console.print("[bold red]Invalid phone number. Enter 10 digits starting with 6, 7, 8 or 9.[/bold red]")
            elif self.check_phno(phno):
                console.print("[bold red]Mobile number already exists. Try another number.[/bold red]")
            else:
                break

        while True:
            email = input("Enter your email: ").strip().lower()

            if not self.valid_email(email):
                console.print("[bold red]Invalid email address.[/bold red]")
            elif self.check_email(email):
                console.print("[bold red]Email already exists. Try another email.[/bold red]")
            else:
                break

        self.get_otp(phno)
        self.get_otp(email)

        a.execute(
            "INSERT INTO user (name, phno, email) VALUES (?, ?, ?)",
            (name, phno, email)
        )
        var.commit()

        self.name = name
        self.phno = phno
        self.email = email
        self.login_status = True

        console.print(Panel(
            f"[bold green]SIGN UP SUCCESSFUL![/bold green]\nWelcome, {self.name}!",
            border_style="green"
        ))
        return True

    def login(self):
        console.print(Panel(
            "[bold cyan]LOGIN TO YOUR ACCOUNT[/bold cyan]",
            border_style="cyan"
        ))

        while True:
            ch = self.get_int("Enter 1 to login with phone or 2 to login with email: ")

            if ch == 1:
                phno = input("Enter your phone number: ").strip()

                if not self.valid_phno(phno):
                    console.print("[bold red]Invalid phone number.[/bold red]")
                    continue

                result = a.execute(
                    "SELECT name, phno, email FROM user WHERE phno = ? LIMIT 1",
                    (phno,)
                )
                customer = result.fetchone()

            elif ch == 2:
                email = input("Enter your email: ").strip().lower()

                if not self.valid_email(email):
                    console.print("[bold red]Invalid email address.[/bold red]")
                    continue

                result = a.execute(
                    "SELECT name, phno, email FROM user WHERE LOWER(email) = LOWER(?) LIMIT 1",
                    (email,)
                )
                customer = result.fetchone()

            else:
                console.print("[bold red]Invalid choice. Select 1 or 2.[/bold red]")
                continue

            if customer is None:
                console.print(Panel(
                    "[bold red]Account not found. Please sign up first.[/bold red]",
                    border_style="red"
                ))
                return False

            self.name, self.phno, self.email = customer
            self.login_status = True

            console.print(Panel(
                f"[bold green]LOGIN SUCCESSFUL![/bold green]\nWelcome back, {self.name}!",
                border_style="green"
            ))
            return True

    def order(self):
        if not self.login_status:
            console.print("[bold red]Login required before placing an order.[/bold red]")
            return

        order_type_table = Table(title="SELECT ORDER TYPE", box=box.ROUNDED, border_style="cyan")
        order_type_table.add_column("Choice", style="yellow", justify="center")
        order_type_table.add_column("Order Type", style="green")
        order_type_table.add_row("1", "Dine In")
        order_type_table.add_row("2", "Takeaway")
        order_type_table.add_row("3", "Home Delivery")
        console.print(order_type_table)

        choice = self.get_int("Enter your choice: ")
        if choice not in (1, 2, 3):
            console.print("[bold red]Invalid order type.[/bold red]")
            return

        self.mode = choice
        menu = list(self.d.keys())

        menu_table = Table(title="RESTAURANT FOOD MENU", box=box.ROUNDED, border_style="cyan")
        menu_table.add_column("No.", justify="center", style="yellow")
        menu_table.add_column("Food Category", style="bold green")

        for index, category in enumerate(menu, 1):
            menu_table.add_row(str(index), category.replace("_", " ").title())

        menu_table.add_row("6", "Finish ordering")
        console.print(menu_table)

        while True:
            ch = self.get_int("Select a food category (1-6): ")

            if ch == 6:
                break

            if ch < 1 or ch > len(menu):
                console.print("[bold red]Invalid category choice.[/bold red]")
                continue

            category = menu[ch - 1]
            items = self.d[category]
            item_names = list(items.keys())

            item_table = Table(
                title=f"{category.replace('_', ' ').title()} MENU",
                box=box.ROUNDED,
                border_style="blue"
            )
            item_table.add_column("No.", justify="center", style="yellow")
            item_table.add_column("Food Item", style="cyan")
            item_table.add_column("Price (Rs.)", justify="right", style="green")

            for index, item_name in enumerate(item_names, 1):
                item_table.add_row(
                    str(index),
                    item_name.replace("_", " ").title(),
                    str(items[item_name])
                )

            console.print(item_table)

            item_choice = self.get_int("Select a food item: ")
            if item_choice < 1 or item_choice > len(item_names):
                console.print("[bold red]Invalid item choice.[/bold red]")
                continue

            quantity = self.get_int("Enter quantity: ")
            if quantity <= 0:
                console.print("[bold red]Quantity must be greater than zero.[/bold red]")
                continue

            # Use the customer's choice, not the loop variable.
            selected_item = item_names[item_choice - 1]
            item_total = quantity * items[selected_item]

            if selected_item in self.cart:
                self.cart[selected_item][0] += quantity
                self.cart[selected_item][1] += item_total
            else:
                self.cart[selected_item] = [quantity, item_total]

            console.print(
                f"[bold green]Added {quantity} x {selected_item.replace('_', ' ')} to your cart.[/bold green]"
            )

        if not self.cart:
            console.print("[yellow]Your cart is empty. No bill has been generated.[/yellow]")
            return

        console.print(Panel(
            "[bold green]YOUR ORDER HAS BEEN PLACED![/bold green]",
            border_style="green"
        ))
        self.disp_bill()

    def calculate_total(self):
        if self.mode == 1:
            extra_charge = 0
        elif self.mode == 2:
            extra_charge = 50
        else:
            extra_charge = 150

        food_total = sum(details[1] for details in self.cart.values())
        return food_total + extra_charge, extra_charge

    def disp_bill(self):
        total, extra_charge = self.calculate_total()

        bill_table = Table(title="CUSTOMER BILL", box=box.DOUBLE, border_style="green")
        bill_table.add_column("Food Item", style="cyan")
        bill_table.add_column("Quantity", justify="center", style="yellow")
        bill_table.add_column("Price (Rs.)", justify="right", style="green")

        for item_name, details in self.cart.items():
            bill_table.add_row(
                item_name.replace("_", " ").title(),
                str(details[0]),
                str(details[1])
            )

        bill_table.add_row("Additional charges", "-", str(extra_charge))
        console.print(bill_table)

        console.print(Panel(
            f"[bold green]TOTAL BILL: Rs. {total}[/bold green]",
            title="PAYMENT SUMMARY",
            border_style="green"
        ))

        self.change_cart()

    def change_cart(self):
        while True:
            cart_table = Table(title="CART MANAGEMENT", box=box.ROUNDED, border_style="cyan")
            cart_table.add_column("Choice", style="yellow", justify="center")
            cart_table.add_column("Action", style="cyan")
            cart_table.add_row("1", "Modify existing items")
            cart_table.add_row("2", "Add more items")
            cart_table.add_row("3", "Pay the bill")
            console.print(cart_table)

            chh = self.get_int("Enter your choice: ")

            if chh == 1:
                entered_name = input("Enter item name from the bill: ").strip()

                # Match the display name to the original dictionary key.
                name = next(
                    (
                        item for item in self.cart
                        if item.replace("_", " ").casefold() == entered_name.casefold()
                    ),
                    None
                )

                if name is None:
                    console.print("[bold red]Item is not present in the cart.[/bold red]")
                    continue

                choice = input("Enter 'i' to increase or 'd' to decrease: ").strip().lower()
                quantity = self.get_int("Enter quantity: ")

                if quantity <= 0:
                    console.print("[bold red]Quantity must be greater than zero.[/bold red]")
                    continue

                unit_price = self.cart[name][1] // self.cart[name][0]

                if choice == "i":
                    self.cart[name][0] += quantity
                    self.cart[name][1] += quantity * unit_price

                elif choice == "d":
                    if quantity >= self.cart[name][0]:
                        del self.cart[name]
                    else:
                        self.cart[name][0] -= quantity
                        self.cart[name][1] -= quantity * unit_price

                else:
                    console.print("[bold red]Invalid modification choice.[/bold red]")
                    continue

                if not self.cart:
                    console.print("[yellow]Your cart is empty. Returning to the start.[/yellow]")
                    return

                console.print("[bold green]Cart updated successfully.[/bold green]")
                self.disp_bill()
                return

            elif chh == 2:
                self.order()
                return

            elif chh == 3:
                while True:
                    total, _ = self.calculate_total()
                    bill = self.get_int(f"Enter the exact bill amount (Rs. {total}): ")

                    if bill == total:
                        console.print(Panel(
                            "[bold green]PAYMENT SUCCESSFUL![/bold green]\n"
                            "Thank you for visiting!",
                            border_style="green"
                        ))
                        self.login_status = False
                        self.cart.clear()
                        return

                    console.print("[bold red]Incorrect amount. Please try again.[/bold red]")

            else:
                console.print("[bold red]Invalid choice. Select 1, 2 or 3.[/bold red]")

    def logout(self):
        self.login_status = False
        self.cart.clear()
        console.print("[yellow]You have been logged out.[/yellow]")


try:
    ob = Dom()
finally:
    var.close()
