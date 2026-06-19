from tinydb import TinyDB, Query

db = TinyDB('viagens.json')

#db.insert({'Destino': 'Rio de Janeiro','Preço': 2500,'Duração': 7,'Quantidade de pessoas': 2,'Data': '15/07/2026'})
#db.insert({'Destino': 'Paris','Preço': 8500,'Duração': 10,'Quantidade de pessoas': 1,'Data': '01/09/2026'})
##db.insert({'Destino': 'Salvador','Preço': 1800,'Duração': 5,'Quantidade de pessoas': 4,'Data': '20/12/2026'})
#db.insert({'Destino': 'Nova York','Preço': 9500,'Duração': 8,'Quantidade de pessoas': 2,'Data': '11/03/2027'})
#db.insert({'Destino': 'Gramado','Preço': 3200,'Duração': 6,'Quantidade de pessoas': 3,'Data': '05/06/2026'})

#Viagem = Query()

#db.update({'Preço': 3500.00}, Viagem['Destino'] == 'Rio de Janeiro')
#db.update({'Preço': 7800.00}, Viagem['Destino'] == 'Paris')
#db.update({'Preço': 5200.00}, Viagem['Destino'] == 'Gramado')

#print('LISTA DE VIAGENS')

#for viagem in db:
  #  print(viagem)
db.remove(doc_ids=[2])
db.remove(doc_ids=[3])
db.remove(doc_ids=[4])

print('LISTA DE VIAGENS RESTANTES')

for viagem in db:
    print(viagem)