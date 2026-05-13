preço = float(input('Digite o preço do produto: R$'))
novo = preço - (preço * 20/ 100)
print(' produto que custava R${:.2f}, na promoção com desconto de 20% vai custar R${:.2f}'.format(preço , novo))