from tinydb import TinyDB, Query

db = TinyDB('musica.json')

#db.insert({'Tipo de instrumento': 'Guitarra','Marca': 'Fender','Preço': 3500,'Cor': 'Vermelho','Nome': 'Antonio'})
#db.insert({'Tipo de instrumento': 'Piano','Marca': 'Yamaha','Preço': 1200,'Cor': 'Preto','Nome': 'Valiu'})
#db.insert({'Tipo de instrumento': 'Violino','Marca': 'Casio','Preço': 5000,'Cor': 'Cinza','Nome': 'Tocavel'})
#db.insert({'Tipo de instrumento': 'Violao','Marca': 'Chevrolle','Preço': 2200,'Cor': 'Ciano','Nome': 'Poco'})
#db.insert({'Tipo de instrumento': 'Baixo','Marca': 'Nutella','Preço': 2800,'Cor': 'Azul','Nome': 'Ovomaltine'})

#Instrumento = Query()

#db.update({'Preço': 1200.00}, Instrumento['Tipo de instrumento'] == 'Guitarra')
#db.update({'Preço': 850.00}, Instrumento['Tipo de instrumento'] == 'Piano')
#db.update({'Preço': 2500.00}, Instrumento['Tipo de instrumento'] == 'Violino')

#print('LISTA DE INSTRUMENTOS')

#for instrumento in db:
  #  print(instrumento)
db.remove(doc_ids=[1])
db.remove(doc_ids=[4])
db.remove(doc_ids=[5])

print('LISTA DE INSTRUMENTOS RESTANTES')

for instrumento in db:
    print(instrumento)