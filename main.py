import sqlite3

def addItem(cursor, id: int, item: str):
    # gets current values 
    cursor.execute("SELECT name FROM IDtoTagDB WHERE id = ?", (id,))
    row = cursor.fetchone()

    if row is None or row[0] is None or row[0] == "":
        newListOfItems = item
    else:
        newListOfItems = row[0] + "," + item

    # update the database
    cursor.execute(
        "UPDATE IDtoTagDB SET name = ? WHERE id = ?",
        (newListOfItems, id)
    )

    return newListOfItems

def removeItem(cursor, id, item: str):
    cursor.execute("SELECT name FROM IDtoTagDB WHERE id = ?", (id,))
    listOfItems = cursor.fetchone()[0]


    listOfItemsAsList = listOfItems.split(",")
    newListOfItems = ""
    for i, itemInList in enumerate(listOfItemsAsList):
        if itemInList == item:
            listOfItemsAsList.remove(item)
            for j, x in enumerate(listOfItemsAsList):
                if(len(newListOfItems) == 0):
                    newListOfItems = x
                else:
                    newListOfItems = x + "," + newListOfItems
            
            # update db
            cursor.execute("UPDATE IDtoTagDB SET name = ? WHERE id = ?", (newListOfItems,id))
            return newListOfItems
    return listOfItems

def printTable(cursor):
    cursor.execute("SELECT * FROM IDtoTagDB")

    # Fetch all results
    rows = cursor.fetchall()

    # Print each row
    for row in rows:
        print(row)

def addUser(cursor, id):
    idIsActive = cursor.execute("SELECT 1 FROM IDtoTagDB WHERE id = ?", (id,))
    if idIsActive: 
        print("id is already active.")
    else: 
        cursor.execute("INSERT INTO IDtoTagDB (id, name) VALUES (?, ?)",(id, "")) 
        print("id was succesfully added.")  

def removeUser(cursor, id):
    cursor.execute("DELETE FROM IDtoTagDB WHERE id = ?", (id,))

    if cursor.rowcount > 0:
        print("id was successufully deleted.")
    else:
        print("id does not exist.")
    return cursor.rowcount > 0




conn = sqlite3.connect("IDtoTagDB.db")

cursor = conn.cursor()

# creates a table which maps id to a string of text. i.e. (201389440: "item1,item2,item3")
cursor.execute("CREATE TABLE IF NOT EXISTS IDtoTagDB (id INTEGER PRIMARY KEY, name TEXT)")


removeUser(cursor, 123456789)
# addItem(cursor, 123456789, "exampleItem1")
conn.commit()

printTable(cursor)
conn.close()
# item1 = input("item 1 > ")
# item2 = input("item 2 > ")

