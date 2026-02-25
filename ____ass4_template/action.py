from persistence import repo, Activitie
import sys

def main(args: list[str]):
    inputfilename = args[1]
    with open(inputfilename) as inputfile:
        for line in inputfile:
            splittedline = line.strip().split(", ")
            product_id = int(splittedline[0])
            quantity = int(splittedline[1])
            activator_id = int(splittedline[2])
            date_str = splittedline[3]

            if quantity == 0:
                continue
            found_product = repo.products.find(id=product_id)
            if not found_product:
                continue
            product = found_product[0]
            # sale
            if quantity < 0:
                if product.quantity + quantity < 0:
                    continue
                product.quantity += quantity
                repo.products.delete(id=product.id)
                repo.products.insert(product)
                repo.activities.insert(Activitie(product_id, quantity, activator_id, date_str))
            else:
                # supply
                product.quantity += quantity
                repo.products.delete(id=product.id)
                repo.products.insert(product)
                repo.activities.insert(Activitie(product_id, quantity, activator_id, date_str))

if __name__ == '__main__':
    main(sys.argv)