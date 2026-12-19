import os
import sqlite3
from flask import Flask, g, render_template, request, jsonify

app = Flask(__name__)
app.config['DATABASE'] = os.path.join(app.instance_path, 'pizzaria.sqlite')
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-troque-em-producao')

os.makedirs(app.instance_path, exist_ok=True)


# ============================================
# CONEXÃO COM O BANCO
# ============================================
def get_db():
    """Abre uma conexão por request e guarda em g."""
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys = ON')
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


# ============================================
# CRIAÇÃO DAS TABELAS
# ============================================
def init_db():
    """Lê o schema.sql e executa (cria tabelas)."""
    db = get_db()
    with app.open_resource('schema.sql', mode='r') as f:
        db.executescript(f.read())
    db.commit()


# ============================================
# POPULA O BANCO COM AS PIZZAS
# ============================================
def seed_db():
    """Insere as pizzas iniciais se a tabela estiver vazia."""
    db = get_db()
    if db.execute('SELECT COUNT(*) FROM pizzas').fetchone()[0] > 0:
        return

    pizzas = [
        # (nome, descricao, preco, categoria, imagem, tag, tag_destaque)
        ('Margherita', 'Molho de tomate italiano, mussarela de búfala, manjericão fresco e azeite extra virgem.', 52.0, 'tradicionais', 'margherita.jpg', 'Mais pedido', 0),
        ('Calabresa', 'Calabresa artesanal fatiada, cebola roxa, orégano e azeitonas pretas.', 49.0, 'tradicionais', 'calabresa.jpg', None, 0),
        ('Portuguesa', 'Presunto, ovos, cebola, ervilha, azeitonas e mussarela derretida.', 56.0, 'tradicionais', 'portuguesa.jpg', None, 0),
        ('Quatro Queijos', 'Mussarela, provolone, gorgonzola e parmesão gratinado.', 58.0, 'tradicionais', 'quatro-queijos.jpg', None, 0),
        ('Mussarela', 'A clássica atemporal: molho artesanal, mussarela e orégano.', 45.0, 'tradicionais', 'mussarela.jpg', None, 0),
        ('Pepperoni Artesanal', 'Pepperoni levemente picante, mussarela e fio de mel picante.', 62.0, 'especiais', 'pepperoni.jpg', 'Novidade', 1),
        ('Frango com Catupiry', 'Frango desfiado temperado, catupiry original e milho verde.', 59.0, 'especiais', 'frango-catupiry.jpg', None, 0),
        ('Bacon & Cheddar', 'Bacon crocante, cheddar cremoso e cebola caramelizada.', 64.0, 'especiais', 'bacon-cheddar.jpg', None, 0),
        ('Vegetariana', 'Abobrinha, berinjela, pimentão, tomate seco e rúcula fresca.', 54.0, 'especiais', 'vegetariana.jpg', None, 0),
        ('Trufada', 'Creme de trufa negra, cogumelos paris, mussarela e parmesão.', 78.0, 'especiais', 'trufada.jpg', None, 0),
        ('Chocolate com Morango', 'Chocolate ao leite derretido, morangos frescos e leite condensado.', 48.0, 'doces', 'chocolate-morango.jpg', None, 0),
        ('Romeu e Julieta', 'Goiabada cremosa com queijo minas frescal e toque de canela.', 42.0, 'doces', 'romeu-julieta.jpg', None, 0),
        ('Refrigerante 2L', 'Coca-Cola, Guaraná ou Fanta — bem gelado.', 12.0, 'bebidas', None, None, 0),
        ('Suco Natural 500ml', 'Laranja, limão, maracujá ou abacaxi com hortelã.', 14.0, 'bebidas', None, None, 0),
        ('Vinho Tinto — Taça', 'Chianti italiano, harmoniza perfeitamente com a Margherita.', 25.0, 'bebidas', None, None, 0),
        ('Cerveja Artesanal 500ml', 'IPA local, refrescante e levemente amarga.', 22.0, 'bebidas', None, None, 0),
    ]

    db.executemany(
        '''INSERT INTO pizzas (nome, descricao, preco, categoria, imagem, tag, tag_destaque)
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        pizzas,
    )
    db.commit()


# ============================================
# COMANDO CLI (opcional — pro PC, não precisa no Pydroid)
# ============================================
@app.cli.command('init-db')
def init_db_command():
    """Cria as tabelas e popula o cardápio manualmente."""
    init_db()
    seed_db()
    print('✅ Banco inicializado e populado com sucesso.')


# ============================================
# AUTO-INIT: garante que o banco existe
# (essencial no Pydroid 3 — roda sozinho)
# ============================================
def ensure_db():
    """Cria as tabelas e popula se o banco ainda não existir."""
    db_path = app.config['DATABASE']
    if not os.path.exists(db_path):
        with app.app_context():
            init_db()
            seed_db()
            print('✅ Banco criado e populado automaticamente.')
    else:
        print('✅ Banco já existe — usando o existente.')


ensure_db()


# ============================================
# ROTAS
# ============================================
@app.route('/')
def index():
    db = get_db()
    pizzas = db.execute('SELECT * FROM pizzas ORDER BY categoria, nome').fetchall()
    return render_template('index.html', pizzas=pizzas)


@app.route('/api/pizzas')
def api_pizzas():
    """Endpoint JSON — útil pra consumir em apps externos."""
    db = get_db()
    rows = db.execute('SELECT * FROM pizzas ORDER BY categoria, nome').fetchall()
    return jsonify([dict(r) for r in rows])


@app.route('/reserva', methods=['POST'])
def criar_reserva():
    """Recebe os dados do formulário e salva no banco."""
    data = request.get_json(silent=True) or request.form

    nome     = (data.get('nome') or '').strip()
    telefone = (data.get('telefone') or '').strip()
    pessoas  = (data.get('pessoas') or '').strip()
    obs      = (data.get('observacoes') or '').strip()

    if not nome or not telefone:
        return jsonify(ok=False, erro='Nome e telefone são obrigatórios.'), 400

    db = get_db()
    db.execute(
        'INSERT INTO reservas (nome, telefone, pessoas, observacoes) VALUES (?, ?, ?, ?)',
        (nome, telefone, pessoas, obs),
    )
    db.commit()

    return jsonify(ok=True, mensagem='Reserva confirmada! Entraremos em contato em breve.')


# ============================================
# INICIALIZAÇÃO
# ============================================
if __name__ == '__main__':
    # host='0.0.0.0' permite acessar pelo navegador do celular
    app.run(host='0.0.0.0', port=5000, debug=True)