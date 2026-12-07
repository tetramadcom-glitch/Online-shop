import sqlite3

def main():
    conn = sqlite3.connect()
    cursor = conn.cursor()
    return conn, cursor

    cursor.execute('''
        CREATE TABLE products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price REAL NOT NULL
    );
    '''
    )
    cursor.execute('''
            CREATE TABLE customers ( customer_id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT NOT NULL, last_name TEXT NOT NULL, email TEXT NOT NULL UNIQUE );
        )
        '''
    )
    cursor.execute('''
        CREATE TABLE orders ( order_id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER NOT NULL, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL, order_date DATE NOT NULL, FOREIGN KEY (customer_id) REFERENCES customers(customer_id), FOREIGN KEY (product_id) REFERENCES products(product_id) );
        )
        '''
    )
    conn.commit()

    while True:
        print("1. Додати продукт")
        print("2. Додати клієнта")
        print("3. Замовити продукт")
        print("4. Переглянути замовлення")
        print("5. Вийти")

        choice = input("Оперіть число для дії: ")

        if choice == '1':
            name = input("Назва продукту: ")
            category = input("Категорія продукту: ")
            price = float(input("Ціна продукту: "))
            cursor.execute('INSERT INTO products (name, category, price) VALUES (?, ?, ?)', (name, category, price))
            conn.commit()
            print("Продукт додано успішно!")

        elif choice == '2':
            first_name = input("Ім'я клієнта: ")
            last_name = input("Прізвище клієнта: ")
            email = input("Email клієнта: ")
            cursor.execute('INSERT INTO customers (first_name, last_name, email) VALUES (?, ?, ?)', (first_name, last_name, email))
            conn.commit()
            print("Клієнта додано успішно!")

        elif choice == '3':
            customer_id = int(input("ID клієнта: "))
            product_id = int(input("ID продукту: "))
            quantity = int(input("Кількість: "))
            order_date = input("Дата замовлення (РРРР-ММ-ДД): ")
            cursor.execute('INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)', (customer_id, product_id, quantity, order_date))
            conn.commit()
            print("Замовлення розміщено успішно!")

        elif choice == '4':
            cursor.execute('SELECT * FROM orders')
            orders = cursor.fetchall()
            for order in orders:
                print(order)

        elif choice == '5':
            break

        else:
            print("Invalid choice! Please try again.")