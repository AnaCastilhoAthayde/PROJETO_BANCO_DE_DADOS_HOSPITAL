import sqlite3

#Criamos a conexão com o banco e guardamos na variavel 'banco
banco = sqlite3.connect('hospital.db')


#Criamos a variavel  cursor e colocamos em uma variavel 
cursor = banco.cursor()

#Selciona A Coluna e nomes especificos
cursor.execute("SELECT * FROM pacientes WHERE medico_responsavel = 'Dr. João'")

#enviando os dados 
banco.commit()

#printar a informação 
print(cursor.fetchall())    