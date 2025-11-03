import sqlite3
banco = sqlite3.connect('banco_de_dados.db')
cursor = banco.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS Usuarios (
#     nome TEXT,
#     idade INTEGER,
#     cpf TEXT(13) PRIMARY KEY,
#     user text
# );
# """)

cursor.execute("DELETE FROM Usuarios")
banco.commit()