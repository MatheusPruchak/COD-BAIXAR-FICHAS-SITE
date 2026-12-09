# Automação de Download de Fichas EPI — Draserv Sul

Automação desenvolvida em Python para localizar funcionários no sistema Draserv Sul e exportar suas respectivas Fichas de EPI.

O processo utiliza Selenium para controlar o navegador, pesquisar matrículas, acessar os registros dos funcionários e realizar a exportação dos documentos.

## Funcionalidades

- Login automatizado no sistema Draserv Sul.
- Leitura de matrículas a partir de um arquivo TXT.
- Pesquisa de funcionários por matrícula.
- Busca inicial na área de Admissão.
- Busca alternativa na área de Colaboradores.
- Identificação da linha correspondente à matrícula pesquisada.
- Acesso ao registro correto do funcionário.
- Navegação até a seção Uniformes.
- Verificação da área de informações de uniformes.
- Exportação automática da Ficha de EPI.
- Exibição do resultado de cada matrícula no terminal.
- Tratamento de erros individuais para permitir a continuidade do processamento.

## Tecnologias utilizadas

- **Python:** linguagem principal.
- **Selenium:** automação da interface web.
- **WebDriverWait:** espera por elementos do sistema.
- **Chrome WebDriver:** controle do navegador.
- **Time:** controle de intervalos durante a navegação.

## Estrutura do projeto

```text
AUTOMACAO_DOWNLOAD_FICHAS_EPI/
│
├── baixar_fichas_epi.py
├── ADMITIDOS.txt
└── README.md
```

## Arquivo de entrada

O programa utiliza o arquivo `ADMITIDOS.txt` para obter as matrículas dos funcionários que terão suas fichas exportadas.

Cada matrícula deve ocupar uma linha.

Exemplo:

```text
12345
12346
12347
12348
```

Linhas vazias são ignoradas automaticamente.

## Processo de execução

### 1. Login no sistema

O Selenium abre o navegador Chrome, acessa a página de login do Draserv Sul e realiza a autenticação.

### 2. Leitura das matrículas

O programa lê todas as matrículas informadas no arquivo `ADMITIDOS.txt`.

### 3. Pesquisa em Admissão

Para cada matrícula, o sistema acessa inicialmente a área de Admissão e realiza a pesquisa.

Se localizar o funcionário, identifica a linha correspondente à matrícula e acessa o registro por meio do botão disponível naquela linha.

### 4. Pesquisa em Colaboradores

Caso a matrícula não seja localizada na área de Admissão, o programa realiza uma segunda tentativa na área de Colaboradores.

### 5. Acesso aos uniformes

Após abrir o registro correto, o programa acessa a seção Uniformes e aguarda a disponibilização das informações.

### 6. Exportação da Ficha EPI

O sistema localiza e aciona o botão `Exportar Ficha EPI`.

O código aguarda alguns segundos para permitir que a exportação seja processada.

### 7. Resultado

O terminal apresenta o resultado de cada matrícula:

- Ficha exportada pela área de Admissão.
- Ficha exportada pela área de Colaboradores.
- Funcionário não encontrado.
- Erro durante o processamento.

## Instalação

### 1. Instalar o Python

Instale uma versão compatível do Python no Windows.

### 2. Instalar a dependência

Execute no terminal:

```bash
pip install selenium
```

### 3. Configurar o Chrome

É necessário ter o Google Chrome instalado.

O Selenium utiliza o Chrome WebDriver para controlar o navegador.

### 4. Preparar os arquivos

- Salve o código como `baixar_fichas_epi.py`.
- Crie o arquivo `ADMITIDOS.txt`.
- Insira as matrículas que serão pesquisadas.
- Mantenha os arquivos na mesma pasta.

## Como executar

Abra o terminal na pasta do projeto e execute:

```bash
python baixar_fichas_epi.py
```

O navegador será iniciado automaticamente e o processamento das matrículas começará.

## Tratamento de erros

O código trata individualmente os erros durante o processamento de cada matrícula.

Dessa forma, uma falha em determinado funcionário não impede necessariamente a tentativa de processamento dos próximos registros.

Também apresenta mensagens quando:

- O funcionário não é encontrado em Admissão.
- A busca alternativa em Colaboradores é iniciada.
- A matrícula não é encontrada em nenhuma das áreas.
- Ocorre algum erro durante a exportação.

## Observações importantes

- O código utiliza credenciais de acesso definidas diretamente no arquivo. Elas devem ser transferidas para variáveis de ambiente antes da publicação.
- O sistema depende da disponibilidade do Draserv Sul.
- Alterações na estrutura das páginas podem exigir ajustes nos seletores XPath.
- A exportação depende do funcionamento do botão disponibilizado pelo sistema.
- O código aguarda cinco segundos após acionar a exportação, mas não verifica explicitamente se o arquivo foi baixado completamente.
- O diretório de download não é configurado diretamente pelo script; depende das configurações do navegador.

## Segurança e privacidade

Este projeto acessa informações funcionais e documentos internos.

- Não publique senhas ou credenciais.
- Não disponibilize matrículas reais de funcionários.
- Não publique fichas de EPI ou documentos internos.
- Utilize dados fictícios em testes.
- Mantenha o acesso ao sistema restrito a usuários autorizados.

---

**Projeto:** Automação de Download de Fichas EPI

**Linguagem:** Python

**Sistema integrado:** Draserv Sul

**Automação:** Selenium

**Objetivo:** Automatizar a pesquisa de funcionários e a exportação de Fichas de EPI.
