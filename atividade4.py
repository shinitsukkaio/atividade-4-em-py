qty_cds = int(input('CDs comprados: '))

cds = []

for i in range(qty_cds):
    price = float(input(f'Preço do {i+1} CD: '))
    cds.append(price)

media = (sum(cds) / qty_cds)

print(f'Total de CDs: {qty_cds}\n'
      f'Valor da coleção: R${sum(cds): .2f}\n'
      f'Valor medio: R${media:.2f}.')