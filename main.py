import oracledb

# Connect to Oracle DB
conn = oracledb.connect(
    user="turtlecode",
    password="turtlecode",
    dsn="test.turtlecode.com:1521/ORCLPDB1"  # replace with your service name
)

cursor = conn.cursor()

# -------------------------
# 1️⃣ INSERT example
# -------------------------
cursor.execute("""
    INSERT INTO BANK_CUSTOMERS (id, first_name, last_name, email, gender, ip_address)
    VALUES (:1, :2, :3, :4, :5, :6)
""", (11, "John", "Doe", "john.doe@example.com", "Male", "192.168.1.11"))

conn.commit()
print("Inserted 1 new record.")

# -------------------------
# 2️⃣ UPDATE example
# -------------------------
cursor.execute("""
    UPDATE BANK_CUSTOMERS
    SET email = :1
    WHERE id = :2
""", ("john.newemail@example.com", 11))

conn.commit()
print("Updated email for record with id = 11.")

# -------------------------
# 3️⃣ DELETE example
# -------------------------
cursor.execute("""
    DELETE FROM BANK_CUSTOMERS
    WHERE id = :1
""", (11,))

conn.commit()
print("Deleted record with id = 11.")

# -------------------------
# 4️⃣ SELECT to verify
# -------------------------
cursor.execute("SELECT * FROM BANK_CUSTOMERS")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Close connection
cursor.close()
conn.close()
