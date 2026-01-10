# AMCFV 🚐📊  
**Aplicativo Móvel para Controle Financeiro de Vans**

O **AMCFV (Aplicativo Móvel para Controle Financeiro de Vans)** é um aplicativo desenvolvido em **Python utilizando o framework Kivy**, com o objetivo de auxiliar motoristas de vans no controle financeiro diário de suas atividades.

O aplicativo permite o registro de corridas, ganhos e gastos, oferecendo uma visão organizada e prática das finanças, com foco em simplicidade, usabilidade e armazenamento local seguro.

---

## 📱 Objetivo do Projeto

O AMCFV foi desenvolvido como um projeto prático de aplicação de conhecimentos em programação, organização de dados e desenvolvimento de aplicações móveis, visando:

- Facilitar o controle financeiro de motoristas autônomos
- Automatizar registros diários de receitas e despesas
- Oferecer uma solução simples, leve e offline
- Possibilitar futura distribuição como aplicativo Android (APK)

---

## 🚀 Funcionalidades

- Cadastro de rotas
- Registro de ganhos e gastos
- Modo **Iniciar Corrida** com botões configuráveis de valores
- Configuração personalizada de preços de passagens
- Armazenamento local dos dados do usuário
- Criação automática dos arquivos necessários na primeira execução
- Interface simples e intuitiva
- Preparado para geração de **executável (.exe)** e **APK Android**

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Kivy**
- **JSON** (armazenamento local)
- **PyInstaller** (geração de executável Windows)
- **Buildozer** (geração de APK Android)
- **Git / GitHub** (controle de versão)

---

## 📂 Estrutura do Projeto

```text
AMCFV/
│── Main.py
│── data/
│   ├── dados_financeiros.template.json
│   ├── precos.template.json
│── README.md
│── .gitignore
|── main.py
```

🔒 Os arquivos .json reais contendo dados do usuário são gerados automaticamente na primeira execução e não são versionados.

▶️ Como Executar o Projeto (Modo Desenvolvimento)
1️⃣ Clonar o repositório
```text
git clone git@github.com:CesarAugustoGP/AMCFV.git
cd AMCFV
```
2️⃣ Instalar dependências
```text
pip install kivy
```
3️⃣ Executar o aplicativo
```text
python Main.py
```
🧪 Testes

Os testes do projeto são realizados por meio da execução direta do aplicativo e validação das funcionalidades principais, como:

    Criação automática dos arquivos JSON

    Registro de ganhos e gastos

    Funcionamento do modo corrida

    Persistência correta dos dados

📦 Geração de Executável (.exe)

Para gerar o executável no Windows:
```text
pyinstaller Main.py --onefile --windowed
```
O arquivo final será gerado na pasta dist/.
📦 Geração de APK (Android / Play Store)

O projeto está preparado para geração de APK utilizando Buildozer.
Requisitos:

    Linux ou WSL

    Python 3

    Buildozer instalado

Comandos básicos:
```text
buildozer init
buildozer -v android debug
```
O APK gerado poderá ser instalado manualmente ou preparado para publicação na Google Play Store.
📌 Diretrizes para Publicação na Play Store

    O aplicativo não coleta dados pessoais

    Todos os dados são armazenados localmente no dispositivo

    Funciona totalmente offline

    Indicado para uso pessoal e profissional

    Categoria sugerida: Finanças / Produtividade

👤 Autor

César Augusto
Projeto desenvolvido com fins acadêmicos e educacionais, aplicando conceitos de desenvolvimento de software e controle financeiro.
📄 Licença

Este projeto é de uso educacional e acadêmico.
Distribuição comercial não autorizada sem consentimento do autor.