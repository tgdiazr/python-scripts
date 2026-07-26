# Student Name:   Tania Diaz
# Date:           May 16, 2026
# Assignment:     Shopping List App
# Description:    A personal shopping list application using OOP. The user
#                 enters items by name, cost, and quantity. The program saves
#                 the list to a file and displays the total cost on screen.
# Time Spent: 4 hours
# Honor Code: "I pledge that this program represents our own program code.
# I received help from no one in designing and debugging my program."


# ShoppingList class to store item data
class ShoppingList:

    def __init__(self, nameOfItem, costOfItem, quantityOfItem):
        self.nameOfItem     = nameOfItem
        self.costOfItem     = costOfItem
        self.quantityOfItem = quantityOfItem

    # Returns the total cost for this item
    def lineTotal(self):
        return self.costOfItem * self.quantityOfItem

    # Returns a formatted string for display
    def __str__(self):
        return (
            f"  {self.nameOfItem:<20}"
            f"  ${self.costOfItem:>7.2f} each"
            f"  x{self.quantityOfItem:>3}"
            f"  = ${self.lineTotal():>8.2f}"
        )


# Adds up the total cost of all items in the list
def calculateTotal(itemList):
    grandTotal = 0.0
    for item in itemList:
        grandTotal += item.lineTotal()
    return grandTotal


# Prints all items and the grand total to the screen
def displayList(itemList):
    print("\n" + "-" * 60)
    print(f"  {'ITEM':<20}  {'UNIT COST':>12}  {'QTY':>4}  {'SUBTOTAL':>10}")
    print("-" * 60)

    for item in itemList:
        print(item)

    grandTotal = calculateTotal(itemList)
    print("-" * 60)
    print(f"  {'TOTAL':>47}  ${grandTotal:>8.2f}")
    print("-" * 60 + "\n")


# Writes the shopping list and total to a text file
def writeToFile(itemList, filename="shopping_list.txt"):
    try:
        outFile = open(filename, "w")

        outFile.write("SHOPPING LIST\n")
        outFile.write("=" * 60 + "\n")
        outFile.write(f"  {'ITEM':<20}  {'UNIT COST':>12}  {'QTY':>4}  {'SUBTOTAL':>10}\n")
        outFile.write("-" * 60 + "\n")

        for item in itemList:
            outFile.write(str(item) + "\n")

        grandTotal = calculateTotal(itemList)
        outFile.write("-" * 60 + "\n")
        outFile.write(f"  {'TOTAL':>47}  ${grandTotal:>8.2f}\n")
        outFile.write("=" * 60 + "\n")

        outFile.close()
        print(f"  List saved to '{filename}'.")

    except IOError as e:
        print(f"  Could not save file: {e}")


# Prompts the user to enter items and returns a list of ShoppingList objects
def getUserItems():
    # itemList is the array that stores all shopping items (bonus)
    itemList = []

    print("\n" + "=" * 60)
    print("         PERSONAL SHOPPING LIST APP")
    print("=" * 60)
    print("  Type 'done' when you are finished adding items.\n")

    while True:
        nameOfItem = input("  Item name (or 'done' to finish): ").strip()

        # Stop the loop once the user types done
        if nameOfItem.lower() == "done":
            if len(itemList) == 0:
                print("  Please add at least one item.\n")
                continue
            break

        if nameOfItem == "":
            print("  Item name cannot be blank.\n")
            continue

        # Validate cost input (bonus: exception handling)
        while True:
            try:
                costOfItem = float(input(f"  Cost of '{nameOfItem}' per unit ($): "))
                if costOfItem < 0:
                    raise ValueError("Cost cannot be negative.")
                break
            except ValueError as e:
                print(f"  Invalid input: {e}\n")

        # Validate quantity input (bonus: exception handling)
        while True:
            try:
                quantityOfItem = int(input(f"  Quantity of '{nameOfItem}': "))
                if quantityOfItem <= 0:
                    raise ValueError("Quantity must be greater than zero.")
                break
            except ValueError as e:
                print(f"  Invalid input: {e}\n")

        # Create the object and add it to the array
        newItem = ShoppingList(nameOfItem, costOfItem, quantityOfItem)
        itemList.append(newItem)
        print(f"  '{nameOfItem}' added.\n")

    return itemList


# Test class with 3 ShoppingList objects to verify the class works correctly
class TestShoppingList:

    def __init__(self):
        # Bonus: test objects stored in an array
        self.testItems = [
            ShoppingList("Organic Milk",    4.99, 2),
            ShoppingList("Sourdough Bread", 6.50, 1),
            ShoppingList("Free-Range Eggs", 7.25, 3),
        ]

    def runTests(self):
        print("\n" + "=" * 60)
        print("       TEST CLASS -- ShoppingList Unit Tests")
        print("=" * 60)

        allPassed = True

        # Test 1: check that attributes are assigned correctly
        item = self.testItems[0]
        assert item.nameOfItem     == "Organic Milk", "FAIL: nameOfItem"
        assert item.costOfItem     == 4.99,           "FAIL: costOfItem"
        assert item.quantityOfItem == 2,              "FAIL: quantityOfItem"
        print("  [PASS] Test 1 - Attributes assigned correctly")

        # Test 2: check lineTotal() -- 4.99 x 2 = 9.98
        assert abs(item.lineTotal() - 9.98) < 0.001, "FAIL: lineTotal"
        print("  [PASS] Test 2 - lineTotal() is correct (4.99 x 2 = 9.98)")

        # Test 3: check calculateTotal() -- 9.98 + 6.50 + 21.75 = 38.23
        expectedTotal = 38.23
        actualTotal   = calculateTotal(self.testItems)
        assert abs(actualTotal - expectedTotal) < 0.001, "FAIL: calculateTotal"
        print(f"  [PASS] Test 3 - calculateTotal() is correct (${actualTotal:.2f})")

        # Test 4: check that __str__() includes the item name
        itemStr = str(self.testItems[1])
        assert "Sourdough Bread" in itemStr, "FAIL: __str__ missing item name"
        print("  [PASS] Test 4 - __str__() contains the item name")

        # Test 5: check that writeToFile() runs without errors
        try:
            writeToFile(self.testItems, "test_output.txt")
            print("  [PASS] Test 5 - writeToFile() ran without errors")
        except Exception as e:
            print(f"  [FAIL] Test 5 - writeToFile() raised: {e}")
            allPassed = False

        # Display the test items on screen for visual confirmation
        print("\n  --- Test list output ---")
        displayList(self.testItems)

        if allPassed:
            print("  All tests passed.\n")
        else:
            print("  One or more tests failed.\n")


# Main function -- runs tests then lets the user build their own list
def main():
    tester = TestShoppingList()
    tester.runTests()

    print("=" * 60)
    choice = input("  Would you like to build your own shopping list? (yes/no): ").strip().lower()

    if choice in ("yes", "y"):
        userItems = getUserItems()
        displayList(userItems)
        writeToFile(userItems, "my_shopping_list.txt")
    else:
        print("\n  Program ended. Output saved to 'test_output.txt'.\n")


if __name__ == "__main__":
    main()
