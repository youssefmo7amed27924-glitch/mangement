import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="resha"
    )


def add_item(name, price):
    db = get_connection()
    cursor = db.cursor()
    sql = "INSERT INTO item (name, price) VALUES (%s, %s)"
    values = (name, price)
    cursor.execute(sql, values)
    db.commit()
    cursor.close()
    db.close()
    print(f"the product: {name} has been added")


def get_all_items():
    db = get_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM item")
    results = cursor.fetchall()
    cursor.close()
    db.close()
    return results

def update_item_price(item_id, new_price):
    db = get_connection()
    cursor = db.cursor()
    sql = "UPDATE item SET price = %s WHERE id = %s"
    values = (new_price, item_id)
    cursor.execute(sql, values)
    db.commit()
    cursor.close()
    db.close()
    print(f"the product: {item_id} to: {new_price}")

def delete_item(item_id):
    db = get_connection()
    cursor = db.cursor()
    sql = "DELETE FROM item WHERE id = %s"
    values = (item_id,)
    cursor.execute(sql, values)
    db.commit()
    cursor.close()
    db.close()
    print(f" the product has been deleted{item_id}")


if __name__ == "__main__":
    pass
    
 