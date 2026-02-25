from persistence import repo, Branche, Supplier, Product, Employee
import sys
import os

def add_branche(splittedline: list[str]):
    b_id = int(splittedline[0])
    location = splittedline[1]
    num_emp = int(splittedline[2])
    repo.branches.insert(Branche(b_id, location, num_emp))

def add_supplier(splittedline: list[str]):
    s_id = int(splittedline[0])
    name = splittedline[1]
    contact = splittedline[2]
    repo.suppliers.insert(Supplier(s_id, name, contact))

def add_product(splittedline: list[str]):
    p_id = int(splittedline[0])
    desc = splittedline[1]
    price = float(splittedline[2])
    qty = int(splittedline[3])
    repo.products.insert(Product(p_id, desc, price, qty))

def add_employee(splittedline: list[str]):
    e_id = int(splittedline[0])
    name = splittedline[1]
    salary = float(splittedline[2])
    branch_id = int(splittedline[3])
    repo.employees.insert(Employee(e_id, name, salary, branch_id))

adders = {
    "B": add_branche,
    "S": add_supplier,
    "P": add_product,
    "E": add_employee
}

def main(args: list[str]):
    inputfilename = args[1]
    repo._close()
    if os.path.isfile("bgumart.db"):
        os.remove("bgumart.db")
    repo.__init__()
    repo.create_tables()
    with open(inputfilename) as inputfile:
        for line in inputfile:
            splittedline = line.strip().split(",")
            record_type = splittedline[0]
            adders[record_type](splittedline[1:])

if __name__ == '__main__':
    main(sys.argv)