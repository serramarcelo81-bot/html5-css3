from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# conexão
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="advo_online"
)

cursor = conexao.cursor(dictionary=True)

# HOME
@app.route("/")
def home():

   

    

    return render_template(
        "index.html"
        
    )

# PESQUISA
@app.route("/pesquisa")
def pesquisa():

    termo = request.args.get("query")

    sql = """
    SELECT DISTINCT direitos.*
    FROM direitos

    LEFT JOIN palavras_chave
    ON direitos.id = palavras_chave.direito_id

    WHERE
    direitos.titulo LIKE %s
    OR direitos.descricao_curta LIKE %s
    OR palavras_chave.palavra LIKE %s
    """

    valor = f"%{termo}%"

    cursor.execute(sql, (valor, valor, valor))

    resultados = cursor.fetchall()

    return render_template(
        "resultados.html",
        resultados=resultados,
        termo=termo
    )

# DIREITOS
@app.route("/categoria/<int:id>")
def categoria(id):

    cursor.execute = ("""
    SELECT * FROM direitos
    WHERE categorias_id = %s
    """, (categorias_id,))

    direitos = cursor.fetchall()

    return render_template(
        "direitos.html",
        direitos=direitos
    )
#FAQ
@app.route("/faq")
def faq():
    return render_template("faq.html")



# EXECUTAR
if __name__ == "__main__":
    app.run(debug=True)


