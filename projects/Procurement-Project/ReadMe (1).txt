=========================================
  README - Procurement Management System
=========================================

HOW TO RUN THE PROGRAM:
------------------------
1. Open PyCharm (or any Python IDE)
2. Open the file: ProcurementSystem.py
3. Click the Run button (green triangle) or press Shift+F10
4. Follow the on-screen menu options

WHAT THE PROGRAM DOES:
------------------------
This program is a simple Procurement Management System built in Python.
It allows users to:
  - Add vendors (supplier name, contact person, email)
  - Create purchase orders linked to a vendor (item, quantity, price)
  - View all vendors on record
  - View all purchase orders with a grand total
  - Search purchase orders by vendor name

The program uses two classes (Vendor and PurchaseOrder) with private
variables, getters, and setters following OOP principles. All features
are connected through a main() function with a menu-driven interface.

FINAL RESULTS:
------------------------
The program performs as expected. Users can add vendors and purchase
orders, and the system correctly calculates totals and displays all
records. The search feature works by matching partial vendor names.

TIME SPENT:
------------------------
Approximately 6 ours total

TOOLS USED TO COORDINATE:
------------------------
- Discord (for messaging and planning)
- Zoom (for screen sharing and pair coding sessions)
- Canvas discussion board

WHO CREATED EACH SECTION:
------------------------
- Vendor class       → Tania Diaz
- PurchaseOrder class → Tania Diaz
- Menu/main functions → Tania Diaz

STRUGGLES & HOW WE SOLVED THEM:
------------------------
- Struggled with connecting the two classes in main() — solved by
  passing the same lists to both functions so they share data.
- Validating numeric input (quantity and price) caused crashes at
  first — solved using try/except blocks to catch ValueError.
- Auto-incrementing PO numbers required using a class variable
  (__po_counter) which we researched and implemented together.

=========================================
