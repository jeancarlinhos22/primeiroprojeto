from tinydb import TinyDB, Query

db = TinyDB('veterinaria.json')

#db.insert({'Nome do animal': 'Choco','Especie': 'Cachorro','Nome do dono': 'Joao valim','Idade do animal': 2,'Raça': 'Pastor alemao'})
#db.insert({'Nome do animal': 'Theo','Especie': 'Gato','Nome do dono': 'Jean','Idade do animal': 3,'Raça': 'longa'})
#db.insert({'Nome do animal': 'maia','Especie': 'Cachorro','Nome do dono': 'mariana','Idade do animal': 2,'Raça': 'pincher'})
#db.insert({'Nome do animal': 'Lola','Especie': 'Gato','Nome do dono': 'Lukas','Idade do animal': 1,'Raça': 'Labrador'})
#db.insert({'Nome do animal': 'kobe','Especie': 'Cachorro','Nome do dono': 'Carlos','Idade do animal': 8,'Raça': 'foxer'})

#Animal = Query()

#db.update({'Nome do dono': 'Fernando Souza'}, Animal['Nome do animal'] == 'Choco')
#db.update({'Nome do dono': 'Carla Mendes'}, Animal['Nome do animal'] == 'Theo')
#db.update({'Nome do dono': 'Lucas Oliveira'}, Animal['Nome do animal'] == 'maia')

#print('LISTA DE ANIMAIS')

#for animal in db:
 #   print(animal)

db.remove(doc_ids=[1])
db.remove(doc_ids=[3])
db.remove(doc_ids=[5])

print('LISTA DE ANIMAIS RESTANTES')

for animal in db:
    print(animal)