# Projeto Calculadora Premium Web 🚀

Este projeto evoluiu de uma ferramenta de terminal para uma aplicação web moderna utilizando Python no backend.

## 🛠️ Tecnologias Utilizadas

- **Python 3.13**: Linguagem principal.
- **Flask**: Micro-framework para o servidor web.
- **HTML5/CSS3**: Estrutura e design (estilo moderno/glassmorphism).
- **JavaScript**: Lógica de interação no navegador.

## 📂 Estrutura do Projeto

- `app.py`: Servidor Flask que processa os cálculos.
- `templates/`: Contém o arquivo HTML da interface.
- `static/`: Contém os arquivos de estilo (CSS) e comportamento (JS).
- `requirements.txt`: Lista de bibliotecas necessárias.

## 🚀 Como Executar

1. Certifique-se de que o ambiente virtual está ativo:
   ```powershell
   .\venv\Scripts\activate
   ```
2. Instale as dependências:
   ```powershell
   pip install -r requirements.txt
   ```
3. Inicie o servidor:
   ```powershell
   python app.py
   ```
4. Abra o navegador em: `http://127.0.0.1:5000`

## 📝 Histórico de Versões

- **v1.0**: Calculadora básica via Terminal (Biblioteca Rich).
- **v2.0**: Migração para interface Web (Flask + Modern UI).
