import mysql.connector

DB_CONFIG = {
    "user": "root",
    "password": "kannu@123",
    "host": "localhost",
    "port": 3306
}

def get_connection(db_name=None):
    """Database ke sath ya bina database ke connection banata hai"""
    config = DB_CONFIG.copy()
    if db_name:
        config["database"] = db_name
    return mysql.connector.connect(**config)

def setup_dynamic_db():
    """User se Database aur Table ka naam aur structure dynamically lena"""
    db_name = input("Enter Database Name: ").strip()
    table_name = input("Enter Table Name: ").strip()

    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
        cur.execute(f"USE `{db_name}`")

        # Check agar table pehle se exist karti hai
        cur.execute(f"SHOW TABLES LIKE '{table_name}'")
        if cur.fetchone():
            print(f"\nTable '{table_name}' pehle se exist karti hai. Direct usse use karenge!")
        else:
            print(f"\nCREATE TABLE '{table_name}':")
            num_cols = int(input("How many columns do you want? "))
            columns_def = []

            for i in range(num_cols):
                print(f"\n--- Column {i+1} ---")
                col_name = input("Column name (e.g., id, name, age): ").strip()
                col_type = input("Data type (e.g., INT, VARCHAR(50), FLOAT): ").strip()
                is_pk = input("Is This Primary Key? (y/n): ").strip().lower()

                col_str = f"`{col_name}` {col_type}"
                if is_pk == "y":
                    col_str += " PRIMARY KEY"
                columns_def.append(col_str)

            create_sql = f"CREATE TABLE `{table_name}` ({', '.join(columns_def)})"
            cur.execute(create_sql)
            print(f"\nTable '{table_name}' created successfully!")

        cur.close()
        conn.close()
        return db_name, table_name

    except mysql.connector.Error as err:
        print("Setup Error:", err)
        exit()

def get_table_columns(cur, table_name):
    """Table ke saare column names aur unke types automatically fetch karta hai"""
    cur.execute(f"DESCRIBE `{table_name}`")
    # Returns list of tuples: (column_name, data_type)
    return [(row[0], row[1]) for row in cur.fetchall()]

def insert_records(cur, conn, table_name):
    """Dynamic columns ke hisaab se multiple records insert karna"""
    cols_info = get_table_columns(cur, table_name)
    col_names = [col[0] for col in cols_info]

    n = int(input("How many rows do you want to insert? "))
    all_values = []

    for i in range(n):
        print(f"\n--- Row {i+1} ---")
        row_vals = []
        for col_name, col_type in cols_info:
            val = input(f"{col_name} ({col_type}): ")
            row_vals.append(val)
        all_values.append(tuple(row_vals))

    placeholders = ", ".join(["%s"] * len(col_names))
    cols_str = ", ".join([f"`{c}`" for c in col_names])
    sql = f"INSERT INTO `{table_name}` ({cols_str}) VALUES ({placeholders})"

    try:
        cur.executemany(sql, all_values)
        conn.commit()
        print(f"\n{cur.rowcount} row(s) successfully inserted!")
    except mysql.connector.Error as err:
        print("Insert Error:", err)

def view_records(cur, table_name):
    """Dynamic columns ke sath poora data table format me dikhana"""
    cols_info = get_table_columns(cur, table_name)
    col_names = [col[0] for col in cols_info]

    cur.execute(f"SELECT * FROM `{table_name}`")
    rows = cur.fetchall()

    if not rows:
        print("\nTable is empty!")
        return

    print(f"\n--- '{table_name}' Records ---")
    header = " | ".join([f"{col:<15}" for col in col_names])
    print(header)
    print("-" * len(header))
    for row in rows:
        print(" | ".join([f"{str(val):<15}" for val in row]))

def update_record(cur, conn, table_name):
    """Kisi bhi column ke basis pe koi bhi column update karna"""
    cols_info = get_table_columns(cur, table_name)
    col_names = [col[0] for col in cols_info]
    print("\nAvailable columns:", ", ".join(col_names))

    target_col = input("Do you want to update the data of any columns? ").strip()
    new_val = input(f"{target_col} new value: ")

    where_col = input("Condition column (e.g., id / roll_no): ").strip()
    where_val = input(f"{where_col} value which you want to update: ")

    sql = f"UPDATE `{table_name}` SET `{target_col}` = %s WHERE `{where_col}` = %s"
    try:
        cur.execute(sql, (new_val, where_val))
        conn.commit()
        if cur.rowcount > 0:
            print("Record updated successfully!")
        else:
            print("No matching record found.")
    except mysql.connector.Error as err:
        print("Update Error:", err)

def delete_record(cur, conn, table_name):
    """Kisi bhi column ki condition se row delete karna"""
    cols_info = get_table_columns(cur, table_name)
    col_names = [col[0] for col in cols_info]
    print("\nAvailable columns:", ", ".join(col_names))

    where_col = input("On the basis of which column do I have to delete it? ").strip()
    where_val = input(f"{where_col} ki value: ")

    sql = f"DELETE FROM `{table_name}` WHERE `{where_col}` = %s"
    try:
        cur.execute(sql, (where_val,))
        conn.commit()
        if cur.rowcount > 0:
            print("Record deleted successfully!")
        else:
            print("No record found.")
    except mysql.connector.Error as err:
        print("Delete Error:", err)

def main():
    db_name, table_name = setup_dynamic_db()

    try:
        conn = get_connection(db_name)
        cur = conn.cursor()

        while True:
            print(f"\n=== MENU [DB: {db_name} | Table: {table_name}] ===")
            print("1. Insert Multiple Rows")
            print("2. View All Rows")
            print("3. Update a Record")
            print("4. Delete a Record")
            print("5. Switch DB / Table")
            print("6. Exit")

            choice = input("Enter Your Choice(1-6): ")

            if choice == "1":
                insert_records(cur, conn, table_name)
            elif choice == "2":
                view_records(cur, table_name)
            elif choice == "3":
                update_record(cur, conn, table_name)
            elif choice == "4":
                delete_record(cur, conn, table_name)
            elif choice == "5":
                cur.close()
                conn.close()
                db_name, table_name = setup_dynamic_db()
                conn = get_connection(db_name)
                cur = conn.cursor()
            elif choice == "6":
                print("Exiting... Bye!")
                break
            else:
                print("Invalid choice! Please Choose Between 1 to 6.")

    except mysql.connector.Error as err:
        print("Database Error:", err)
    finally:
        if 'cur' in locals() and cur:
            cur.close()
        if 'conn' in locals() and conn.is_connected():
            conn.close()

if __name__ == "__main__":
    main()