from db import conectar
from produto import Produto

class GestorEstoque:

    # ---------------- CADASTRAR ----------------
    def cadastrar_produto(self, nome, descricao, quantidade, preco):
        conn = conectar()
        cursor = conn.cursor()
        sql = "INSERT INTO produtos (nome, descricao, quantidade, preco) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (nome, descricao, quantidade, preco))
        conn.commit()

        print("Produto cadastrado com sucesso!")
        cursor.close()
        conn.close()

    # ---------------- CONSULTAR ----------------
    def listar_produtos(self):
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM produtos")
        resultados = cursor.fetchall()

        produtos = [Produto(*r) for r in resultados]

        for p in produtos:
            print(p)

        cursor.close()
        conn.close()

    # ---------------- ATUALIZAR ----------------
    def atualizar_quantidade(self, id_produto, nova_quantidade):
        conn = conectar()
        cursor = conn.cursor()

        sql = "UPDATE produtos SET quantidade = %s WHERE id = %s"
        cursor.execute(sql, (nova_quantidade, id_produto))
        conn.commit()

        print("Quantidade atualizada!")
        cursor.close()
        conn.close()

    # ---------------- REMOVER ----------------
    def remover_produto(self, id_produto):
        conn = conectar()
        cursor = conn.cursor()

        sql = "DELETE FROM produtos WHERE id = %s"
        cursor.execute(sql, (id_produto,))
        conn.commit()

        print("Produto removido com sucesso!")
        cursor.close()
        conn.close()

    # ---------------- REGISTRAR VENDA ----------------
    def registrar_venda(self, produto_id, quantidade_vendida):
        conn = conectar()
        cursor = conn.cursor()

        # Verifica estoque
        cursor.execute("SELECT quantidade FROM produtos WHERE id = %s", (produto_id,))
        estoque = cursor.fetchone()

        if not estoque or estoque[0] < quantidade_vendida:
            print("Estoque insuficiente!")
            return

        # Desconta estoque
        cursor.execute(
            "UPDATE produtos SET quantidade = quantidade - %s WHERE id = %s",
            (quantidade_vendida, produto_id)
        )

        # Registra venda
        cursor.execute(
            "INSERT INTO vendas (produto_id, quantidade_vendida) VALUES (%s, %s)",
            (produto_id, quantidade_vendida)
        )

        conn.commit()

        print("Venda registrada com sucesso!")
        cursor.close()
        conn.close()
