from tinydb import TinyDB, Query
db = TinyDB('banco.json')

#db.update({'Preço': 45.90}, Livro['Título'] == 'Gente grande', doc_ids=[2])
#db.update({'Preço': 59.99}, Livro['Título'] == 'Rua do medo',doc_ids=[3])
#db.update({'Preço': 32.50}, Livro['Título'] == 'Fifa22')

# Exibir todos os livros
#print('LISTA DE LIVROS')

#for livro in db:
   # print(livro)
#Livro = Query()

#db.update({'Preço': 45.90}, Livro['Título'] == 'Gente grande')
#db.update({'Preço': 59.99}, Livro['Título'] == 'Rua do medo')
#db.update({'Preço': 32.50}, Livro['Título'] == 'Fifa22')

#print('LISTA DE LIVROS')

#for livro in db:
 #   print(livro)

db.remove(doc_ids=[2])
db.remove(doc_ids=[3])
db.remove(doc_ids=[5])

print('LISTA DE LIVROS RESTANTES')

for livro in db:
    print(livro)
