import sqlite3
from persistence import repo

def main():
    conn = sqlite3.connect('bgumart.db')
    c = conn.cursor()

    print("Activities")
    c.execute("SELECT product_id, quantity, activator_id, date FROM activities ORDER BY date")
    rows = c.fetchall()
    for row in rows:
        print(row)

    print("\nBranches")
    c.execute("SELECT * FROM branches ORDER BY id")
    rows = c.fetchall()
    for row in rows:
        print(row)

    print("\nEmployees")
    c.execute("SELECT * FROM employees ORDER BY id")
    rows = c.fetchall()
    for row in rows:
        print(row)

    print("\nProducts")
    c.execute("SELECT * FROM products ORDER BY id")
    rows = c.fetchall()
    for row in rows:
        print(row)

    print("\nSuppliers")
    c.execute("SELECT * FROM suppliers ORDER BY id")
    rows = c.fetchall()
    for row in rows:
        print(row)

    print("\nEmployees report")
    c.execute("""
        SELECT e.name, e.salary, b.location,
               IFNULL((SELECT SUM(-a.quantity * p.price)
                       FROM activities a JOIN products p ON a.product_id=p.id
                       WHERE a.quantity<0 AND a.activator_id=e.id),0)
        FROM employees e JOIN branches b ON e.branche=b.id
        ORDER BY e.name
    """)
    report_rows = c.fetchall()
    for row in report_rows:
        print(row[0], row[1], row[2], row[3])

    print("\nActivities report")
    c.execute("""
        SELECT a.date, p.description, a.quantity,
               CASE WHEN a.quantity<0 THEN e.name ELSE NULL END as seller_name,
               CASE WHEN a.quantity>0 THEN s.name ELSE NULL END as supplier_name
        FROM activities a
        JOIN products p ON a.product_id=p.id
        LEFT JOIN employees e ON a.activator_id=e.id
        LEFT JOIN suppliers s ON a.activator_id=s.id
        ORDER BY a.date
    """)
    act_rows = c.fetchall()
    if act_rows:
        for row in act_rows:
            print(row)

    conn.close()

if __name__ == '__main__':
    main()