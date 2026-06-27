from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# CONEXÃO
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

    
    return render_template("index.html" )

# PESQUISA
@app.route("/pesquisa")
def pesquisa():

    termo = request.args.get("query", "").lower()

    ignorar = [
        "posso", "fazer", "como", "onde",
        "quando", "qual", "quais", "uma",
        "para", "com", "sem", "dos",
        "das", "nos", "nas", "de",
        "do", "da", "e", "ou",
        "no", "na"
    ]

    palavras = [
        p for p in termo.split()
        if p not in ignorar
    ]

    cursor.execute("""
        SELECT *
        FROM direitos
    """)

    direitos = cursor.fetchall()

    resultados = []

    for direito in direitos:

        pontos = 0

        # TÍTULO
        for palavra in palavras:

            if palavra in direito["titulo"].lower():
                pontos += 10

        # DESCRIÇÃO CURTA
        for palavra in palavras:

            if palavra in direito["descricao_curta"].lower():
                pontos += 4

        # CONTEÚDO FORMAL
        for palavra in palavras:

            if palavra in direito["conteudo_formal"].lower():
                pontos += 2

        # CONTEÚDO SIMPLIFICADO
        for palavra in palavras:

            if palavra in direito["conteudo_simplificado"].lower():
                pontos += 2

        # PALAVRAS CHAVE

        cursor.execute("""
            SELECT *
            FROM palavras_chave
            WHERE direitos_id = %s
        """, (direito["id"],))

        palavras_bd = cursor.fetchall()

        for item in palavras_bd:

            for palavra in palavras:

                if palavra in item["palavras"].lower():
                    pontos += 6

        # FAQ

        cursor.execute("""
            SELECT *
            FROM faq
            WHERE direitos_id = %s
        """, (direito["id"],))

        faq = cursor.fetchall()

        direito["faq"] = faq

        for item in faq:

            for palavra in palavras:

                if palavra in item["pergunta"].lower():
                    pontos += 3

                if palavra in item["resposta_formal"].lower():
                    pontos += 1

                if palavra in item["resposta_simplificada"].lower():
                    pontos += 1

        # Só adiciona se encontrou alguma coisa

        if pontos > 0:

            resultados.append({
                "direito": direito,
                "pontos": pontos
            })

    # Ordenar pela pontuação

    resultados.sort(
        key=lambda x: x["pontos"],
        reverse=True
    )

    # Extrair apenas os direitos

    resultados = [
        item["direito"]
        for item in resultados
    ]

    total = len(resultados)

    return render_template(
        "resultados.html",
        resultados=resultados,
        termo=termo,
        total=total
    )


 # TRABALHADOR
@app.route("/categoria/1")
def trabalhador():

    termo = request.args.get("query", "").lower()

    ignorar = [
        "posso", "fazer", "como", "onde",
        "quando", "qual", "quais", "uma",
        "para", "com", "sem", "dos",
        "das", "nos", "nas", "de",
        "do", "da", "e", "ou",
        "no", "na"
    ]

    # SEM PESQUISA
    if termo == "":

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 1
            ORDER BY RAND()
            LIMIT 3
        """)

        direitos = cursor.fetchall()

    # COM PESQUISA
    else:

        palavras = [
            p for p in termo.split()
            if p not in ignorar
        ]

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 1
        """)

        lista_direitos = cursor.fetchall()

        resultados = []

        for direito in lista_direitos:

            pontos = 0

            # TÍTULO
            for palavra in palavras:
                if palavra in direito["titulo"].lower():
                    pontos += 10

            # DESCRIÇÃO CURTA
            for palavra in palavras:
                if palavra in direito["descricao_curta"].lower():
                    pontos += 4

            # CONTEÚDO FORMAL
            for palavra in palavras:
                if palavra in direito["conteudo_formal"].lower():
                    pontos += 2

            # CONTEÚDO SIMPLIFICADO
            for palavra in palavras:
                if palavra in direito["conteudo_simplificado"].lower():
                    pontos += 2

            # PALAVRAS CHAVE

            cursor.execute("""
                SELECT *
                FROM palavras_chave
                WHERE direitos_id = %s
            """, (direito["id"],))

            palavras_bd = cursor.fetchall()

            for item in palavras_bd:

                for palavra in palavras:

                    if palavra in item["palavras"].lower():
                        pontos += 6

            # FAQ

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            faq = cursor.fetchall()

            direito["faq"] = faq

            for item in faq:

                for palavra in palavras:

                    if palavra in item["pergunta"].lower():
                        pontos += 3

                    if palavra in item["resposta_formal"].lower():
                        pontos += 1

                    if palavra in item["resposta_simplificada"].lower():
                        pontos += 1

            if pontos > 0:

                resultados.append({
                    "direito": direito,
                    "pontos": pontos
                })

        resultados.sort(
            key=lambda x: x["pontos"],
            reverse=True
        )

        direitos = []

        for item in resultados:
            direitos.append(item["direito"])

    # CARREGAR FAQ PARA OS DIREITOS EXIBIDOS

    for direito in direitos:

        if "faq" not in direito:

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            direito["faq"] = cursor.fetchall()

    return render_template(
        "direitos.html",
        direitos=direitos,
        termo=termo
    )



# MULHER
# TRABALHADOR
@app.route("/categoria/2")
def mulher():

    termo = request.args.get("query", "").lower()

    ignorar = [
        "posso", "fazer", "como", "onde",
        "quando", "qual", "quais", "uma",
        "para", "com", "sem", "dos",
        "das", "nos", "nas", "de",
        "do", "da", "e", "ou",
        "no", "na"
    ]

    # SEM PESQUISA
    if termo == "":

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 2
            ORDER BY RAND()
            LIMIT 3
        """)

        direitos = cursor.fetchall()

    # COM PESQUISA
    else:

        palavras = [
            p for p in termo.split()
            if p not in ignorar
        ]

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 2
        """)

        lista_direitos = cursor.fetchall()

        resultados = []

        for direito in lista_direitos:

            pontos = 0

            # TÍTULO
            for palavra in palavras:
                if palavra in direito["titulo"].lower():
                    pontos += 10

            # DESCRIÇÃO CURTA
            for palavra in palavras:
                if palavra in direito["descricao_curta"].lower():
                    pontos += 4

            # CONTEÚDO FORMAL
            for palavra in palavras:
                if palavra in direito["conteudo_formal"].lower():
                    pontos += 2

            # CONTEÚDO SIMPLIFICADO
            for palavra in palavras:
                if palavra in direito["conteudo_simplificado"].lower():
                    pontos += 2

            # PALAVRAS CHAVE

            cursor.execute("""
                SELECT *
                FROM palavras_chave
                WHERE direitos_id = %s
            """, (direito["id"],))

            palavras_bd = cursor.fetchall()

            for item in palavras_bd:

                for palavra in palavras:

                    if palavra in item["palavras"].lower():
                        pontos += 6

            # FAQ

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            faq = cursor.fetchall()

            direito["faq"] = faq

            for item in faq:

                for palavra in palavras:

                    if palavra in item["pergunta"].lower():
                        pontos += 3

                    if palavra in item["resposta_formal"].lower():
                        pontos += 1

                    if palavra in item["resposta_simplificada"].lower():
                        pontos += 1

            if pontos > 0:

                resultados.append({
                    "direito": direito,
                    "pontos": pontos
                })

        resultados.sort(
            key=lambda x: x["pontos"],

            reverse=True
        )

        direitos = []

        for item in resultados:
            direitos.append(item["direito"])

    # CARREGAR FAQ PARA OS DIREITOS EXIBIDOS

    for direito in direitos:

        if "faq" not in direito:

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            direito["faq"] = cursor.fetchall()

    return render_template(
        "direitos_m.html",
        direitos=direitos,
        termo=termo
    )

# FAMÍLIA
# TRABALHADOR
@app.route("/categoria/3")
def familia():

    termo = request.args.get("query", "").lower()

    ignorar = [
        "posso", "fazer", "como", "onde",
        "quando", "qual", "quais", "uma",
        "para", "com", "sem", "dos",
        "das", "nos", "nas", "de",
        "do", "da", "e", "ou",
        "no", "na"
    ]

    # SEM PESQUISA
    if termo == "":

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 3
            ORDER BY RAND()
            LIMIT 3
        """)

        direitos = cursor.fetchall()

    # COM PESQUISA
    else:

        palavras = [
            p for p in termo.split()
            if p not in ignorar
        ]

        cursor.execute("""
            SELECT *
            FROM direitos
            WHERE categorias_id = 3
        """)

        lista_direitos = cursor.fetchall()

        resultados = []

        for direito in lista_direitos:

            pontos = 0

            # TÍTULO
            for palavra in palavras:
                if palavra in direito["titulo"].lower():
                    pontos += 10

            # DESCRIÇÃO CURTA
            for palavra in palavras:
                if palavra in direito["descricao_curta"].lower():
                    pontos += 4

            # CONTEÚDO FORMAL
            for palavra in palavras:
                if palavra in direito["conteudo_formal"].lower():
                    pontos += 2

            # CONTEÚDO SIMPLIFICADO
            for palavra in palavras:
                if palavra in direito["conteudo_simplificado"].lower():
                    pontos += 2

            # PALAVRAS CHAVE

            cursor.execute("""
                SELECT *
                FROM palavras_chave
                WHERE direitos_id = %s
            """, (direito["id"],))

            palavras_bd = cursor.fetchall()

            for item in palavras_bd:

                for palavra in palavras:

                    if palavra in item["palavras"].lower():
                        pontos += 6

            # FAQ

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            faq = cursor.fetchall()

            direito["faq"] = faq

            for item in faq:

                for palavra in palavras:

                    if palavra in item["pergunta"].lower():
                        pontos += 3

                    if palavra in item["resposta_formal"].lower():
                        pontos += 1

                    if palavra in item["resposta_simplificada"].lower():
                        pontos += 1

            if pontos > 0:

                resultados.append({
                    "direito": direito,
                    "pontos": pontos
                })

        resultados.sort(
            key=lambda x: x["pontos"],
            reverse=True
        )

        direitos = []

        for item in resultados:
            direitos.append(item["direito"])

    # CARREGAR FAQ PARA OS DIREITOS EXIBIDOS

    for direito in direitos:

        if "faq" not in direito:

            cursor.execute("""
                SELECT *
                FROM faq
                WHERE direitos_id = %s
            """, (direito["id"],))

            direito["faq"] = cursor.fetchall()

    return render_template(
        "direitos_f.html",
        direitos=direitos,
        termo=termo
    )



#FAQ
@app.route("/faq")
def faq():
    return render_template("faq.html")

#NOVA ROTA
@app.route("/direito/<int:id>")
def direito(id):

    cursor.execute("""
        SELECT *
        FROM direitos
        WHERE id = %s
    """, (id,))

    direito = cursor.fetchone()

    cursor.execute("""
        SELECT *
        FROM faq
        WHERE direitos_id = %s
    """, (id,))

    direito["faq"] = cursor.fetchall()

    if direito["categorias_id"] == 1:
        pagina = "direitos.html"

    elif direito["categorias_id"] == 2:
        pagina = "direitos_m.html"

    else:
        pagina = "direitos_f.html"

    return render_template(
        pagina,
        direitos=[direito]
    )


# EXECUTAR
if __name__ == "__main__":
    app.run(debug=True)

    
    




