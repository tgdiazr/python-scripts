# Student Name: Tania Diaz
# Date: May 3, 2026
# Description: This program is a simple Procurement System that allows users
#              to manage vendors and purchase orders. Users can add vendors,
#              create purchase orders, view all records, and search by vendor.
#              The program uses two classes: Vendor and PurchaseOrder, each
#              created by a different team member, brought together in main().
# Time Spent: Approximately 6 hours
# Honor Code: I pledge that this program represents our own program code.
#             I received help from (no one) in designing and debugging my program.

# ─────────────────────────────────────────────────────────────────────────────
# CLASS: Vendor  (created by Tania Diaz)
# Represents a vendor/supplier with a name, contact, and email
# ─────────────────────────────────────────────────────────────────────────────

class Vendor:
    """Stores information about a vendor/supplier."""

    def __init__(self, name, contact, email):
        """Initialize private vendor attributes."""
        self.__name = name          # Private: vendor company name
        self.__contact = contact    # Private: contact person name
        self.__email = email        # Private: contact email address

    # ── Setters ──────────────────────────────────────────────────────────────
    def setName(self, name):
        """Setter: update vendor name."""
        self.__name = name

    def setContact(self, contact):
        """Setter: update contact person."""
        self.__contact = contact

    def setEmail(self, email):
        """Setter: update contact email."""
        self.__email = email

    # ── Getters ──────────────────────────────────────────────────────────────
    def getName(self):
        """Getter: return vendor name."""
        return self.__name

    def getContact(self):
        """Getter: return contact person."""
        return self.__contact

    def getEmail(self):
        """Getter: return contact email."""
        return self.__email

    def displayInfo(self):
        """Display vendor details in a readable format."""
        print(f"  Vendor  : {self.__name}")
        print(f"  Contact : {self.__contact}")
        print(f"  Email   : {self.__email}")


# ─────────────────────────────────────────────────────────────────────────────
# CLASS: PurchaseOrder  (created by Tania Diaz)
# Represents a purchase order linked to a vendor
# ─────────────────────────────────────────────────────────────────────────────

class PurchaseOrder:
    """Stores information about a purchase order."""

    # Class variable: auto-increments PO number for each new order
    __po_counter = 1000

    def __init__(self, vendor_name, item, quantity, unit_price):
        """Initialize private purchase order attributes."""
        PurchaseOrder.__po_counter += 1                      # Increment PO counter
        self.__po_number = PurchaseOrder.__po_counter        # Auto-assign PO number
        self.__vendor_name = vendor_name                     # Private: vendor name
        self.__item = item                                   # Private: item ordered
        self.__quantity = quantity                           # Private: quantity
        self.__unit_price = unit_price                       # Private: price per unit

    # ── Setters ──────────────────────────────────────────────────────────────
    def setItem(self, item):
        """Setter: update item description."""
        self.__item = item

    def setQuantity(self, quantity):
        """Setter: update quantity (must be positive)."""
        if quantity > 0:
            self.__quantity = quantity
        else:
            print("Error: Quantity must be greater than 0.")

    def setUnitPrice(self, price):
        """Setter: update unit price (must be positive)."""
        if price > 0:
            self.__unit_price = price
        else:
            print("Error: Price must be greater than 0.")

    # ── Getters ──────────────────────────────────────────────────────────────
    def getPoNumber(self):
        """Getter: return PO number."""
        return self.__po_number

    def getVendorName(self):
        """Getter: return vendor name."""
        return self.__vendor_name

    def getItem(self):
        """Getter: return item description."""
        return self.__item

    def getQuantity(self):
        """Getter: return quantity."""
        return self.__quantity

    def getUnitPrice(self):
        """Getter: return unit price."""
        return self.__unit_price

    def getTotalCost(self):
        """Calculate and return total cost (quantity x unit price)."""
        return self.__quantity * self.__unit_price

    def displayInfo(self):
        """Display purchase order details in a readable format."""
        print(f"  PO #    : {self.__po_number}")
        print(f"  Vendor  : {self.__vendor_name}")
        print(f"  Item    : {self.__item}")
        print(f"  Qty     : {self.__quantity}")
        print(f"  Price   : ${self.__unit_price:.2f} each")
        print(f"  TOTAL   : ${self.getTotalCost():.2f}")


# ─────────────────────────────────────────────────────────────────────────────
# FUNCTIONS  (module functions that support the program)
# ─────────────────────────────────────────────────────────────────────────────

def addVendor(vendor_list):
    """Prompt user for vendor details and add a new Vendor to the list."""
    print("\n--- Add New Vendor ---")
    name = input("Vendor name    : ").strip()
    contact = input("Contact person : ").strip()
    email = input("Email address  : ").strip()

    # Create Vendor object and add to list
    vendor = Vendor(name, contact, email)
    vendor_list.append(vendor)
    print(f"\n✔ Vendor '{name}' added successfully!")


def addPurchaseOrder(po_list, vendor_list):
    """Prompt user for order details and add a new PurchaseOrder to the list."""
    print("\n--- Create Purchase Order ---")

    # Show available vendors first
    if not vendor_list:
        print("No vendors found. Please add a vendor first.")
        return

    print("Available vendors:")
    for i, v in enumerate(vendor_list):
        print(f"  {i + 1}. {v.getName()}")

    # Get vendor selection
    try:
        choice = int(input("Select vendor number: ")) - 1
        if choice < 0 or choice >= len(vendor_list):
            print("Invalid selection.")
            return
        vendor_name = vendor_list[choice].getName()
    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    item = input("Item description : ").strip()

    # Validate quantity input
    try:
        quantity = int(input("Quantity         : "))
        unit_price = float(input("Unit price ($)   : "))
    except ValueError:
        print("Invalid input. Quantity and price must be numbers.")
        return

    # Create PurchaseOrder object and add to list
    po = PurchaseOrder(vendor_name, item, quantity, unit_price)
    po_list.append(po)
    print(f"\n✔ Purchase Order #{po.getPoNumber()} created! Total: ${po.getTotalCost():.2f}")


def viewAllVendors(vendor_list):
    """Display all vendors in the list."""
    print("\n--- All Vendors ---")
    if not vendor_list:
        print("No vendors on record.")
        return
    for i, v in enumerate(vendor_list):
        print(f"\nVendor #{i + 1}:")
        v.displayInfo()


def viewAllOrders(po_list):
    """Display all purchase orders in the list."""
    print("\n--- All Purchase Orders ---")
    if not po_list:
        print("No purchase orders on record.")
        return
    total_all = 0
    for po in po_list:
        print()
        po.displayInfo()
        total_all += po.getTotalCost()
    print(f"\n{'─' * 30}")
    print(f"  GRAND TOTAL: ${total_all:.2f}")


def searchByVendor(po_list):
    """Search purchase orders by vendor name."""
    print("\n--- Search Orders by Vendor ---")
    keyword = input("Enter vendor name to search: ").strip().lower()
    results = [po for po in po_list if keyword in po.getVendorName().lower()]

    if not results:
        print(f"No orders found for '{keyword}'.")
    else:
        print(f"\nOrders matching '{keyword}':")
        for po in results:
            print()
            po.displayInfo()


def showMenu():
    """Display the main menu options."""
    print("\n" + "=" * 35)
    print("   PROCUREMENT MANAGEMENT SYSTEM")
    print("=" * 35)
    print("  1. Add a Vendor")
    print("  2. Create a Purchase Order")
    print("  3. View All Vendors")
    print("  4. View All Purchase Orders")
    print("  5. Search Orders by Vendor")
    print("  6. Exit")
    print("=" * 35)


# ─────────────────────────────────────────────────────────────────────────────
# MAIN FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def main():
    """Main function: runs the procurement system menu loop."""
    vendor_list = []        # List to store Vendor objects
    po_list = []            # List to store PurchaseOrder objects

    print("\nWelcome to the Procurement Management System!")

    # Main menu loop
    while True:
        showMenu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            addVendor(vendor_list)
        elif choice == '2':
            addPurchaseOrder(po_list, vendor_list)
        elif choice == '3':
            viewAllVendors(vendor_list)
        elif choice == '4':
            viewAllOrders(po_list)
        elif choice == '5':
            searchByVendor(po_list)
        elif choice == '6':
            print("\nGoodbye! Thank you for using the Procurement System.\n")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


# ─────────────────────────────────────────────────────────────────────────────
# Run the program
# ─────────────────────────────────────────────────────────────────────────────
main()
