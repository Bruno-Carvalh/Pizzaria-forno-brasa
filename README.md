<div align="center">

# 🍕 Pizzaria Forno Brasa

### Sabor de verdade, direto do forno para sua casa

[Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python&logoColor=white)
[Flask](https://img.shields.io/badge/Flask-3.0-black?style=for-the-badge&logo=flask&logoColor=white)
[HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
[CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
[JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
[Render](https://img.shields.io/badge/Deploy-Render-46e3b7?style=for-the-badge&logo=render&logoColor=black)

**🔗 Site online:** [pizzaria-forno-brasa-1.onrender.com](https://pizzaria-forno-brasa-1.onrender.com/)

</div>

---

## 📖 Sobre

O site da **Pizzaria Forno Brasa** foi criado para apresentar a pizzaria na internet, mostrar o cardápio e facilitar o contato com os clientes.

Feito com **Python + Flask** no backend e **HTML, CSS e JavaScript** no frontend, com visual responsivo para celular e computador.

---

## ✨ Funcionalidades

- 🍕 Página inicial da pizzaria
- 📋 Cardápio completo
- 📍 Informações e contato
- 📱 Totalmente responsivo
- 🚀 Deploy automático no Render

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
| :--- | :--- |
| **Python** | Backend, servidor |
| **Flask** | Framework web, rotas e templates |
| **Jinja2** | Templates HTML dinâmicos |
| **HTML5** | Estrutura das páginas |
| **CSS3** | Estilo, layout e responsividade |
| **JavaScript** | Interações e dinamismo da página |
| **Gunicorn** | Servidor em produção |
| **Render** | Hospedagem e deploy |

---

## 📁 Estrutura do projeto

    pizzaria-forno-brasa/
    ├── app.py                  # Backend em Python / Flask
    ├── requirements.txt        # Dependências do Python
    ├── instance/
    ├── static/
    │   ├── css/
    │   │   └── style.css       # Estilos em CSS
    │   ├── js/
    │   │   └── script.js       # Scripts em JavaScript
    │   └── img/                # Imagens
    └── templates/
        ├── base.html           # Template base em HTML
        ├── index.html          # Página inicial
        └── cardapio.html       # Página do cardápio

---

## 🚀 Como rodar localmente

    # 1. Clone o repositório
    git clone https://github.com/bruno-py_/pizzaria-forno-brasa.git
    cd pizzaria-forno-brasa

    # 2. Instale as dependências do Python
    pip install -r requirements.txt

    # 3. Rode o projeto
    python app.py

Abra no navegador:

    http://127.0.0.1:5000

---

## 🌐 Deploy no Render

| Configuração | Valor |
| :--- | :--- |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |
| **Root Directory** | *(vazio)* |

> ⚠️ O `gunicorn` precisa estar no `requirements.txt`, senão dá erro `command not found`.

---

## 👨‍💻 Autor

**Bruno Carvalho de Abreu Lucas**
GitHub: [@bruno-py_](https://github.com/bruno-py_)

---

<div align="center">

Feito com 🍕, Python, HTML, CSS e JavaScript

</div># Pizzaria-forno-brasa