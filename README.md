# Crachagenerator

Gerador de crachás para eventos, retiros e encontros. A partir de duas planilhas do Excel, uma com as pessoas e outra com as equipes, o script desenha um crachá para cada participante e monta as folhas prontas para impressão.

Foi criado para resolver um problema real: produzir os crachás de um retiro católico, o VEM, sem precisar editar cada um à mão.

![Exemplo de crachá](docs/cracha-exemplo.png)

> Todos os nomes nas imagens e na planilha de exemplo são fictícios.

## O que ele faz

- Lê os participantes e as equipes de planilhas `.xlsx`.
- Aplica as cores de cada equipe à borda e aos textos.
- Reduz o tamanho da fonte quando o nome não cabe no espaço disponível.
- Gera crachás de 9 × 6 cm em alta resolução (960 DPI).
- Cria dois crachás em branco por equipe, para imprevistos.
- Agrupa os crachás em folhas de 8 (2 × 4) para impressão.

![Exemplo de folha com 8 crachás](docs/folha-exemplo.png)

## Tecnologias

- Python 3.12
- [Pillow](https://python-pillow.org/), para desenhar os crachás
- [openpyxl](https://openpyxl.readthedocs.io/), para ler as planilhas

## Como usar

```bash
git clone https://github.com/TiagoBuson/Crachagenerator.git
cd Crachagenerator

python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # Linux/macOS

pip install -r requirements.txt
python gerar_crachas.py
```

Sem nenhuma configuração, o script usa os dados fictícios de `Pessoas.exemplo.xlsx`. O resultado fica em:

- `crachas/total/`: um arquivo PNG por crachá
- `crachas/mergedCrachas/`: folhas com 8 crachás

Antes de gerar uma nova leva, esvazie a pasta `crachas/`. As folhas são montadas com todos os crachás que estiverem lá.

### Usando os seus dados

Crie um arquivo `Pessoas.xlsx` na raiz do projeto, com a primeira linha de cabeçalho:

| Apelido | Equipe/Troca | Nome |
| --- | --- | --- |
| Fulano | Canto | Fulano de Tal |

O nome da equipe precisa ser idêntico ao cadastrado em `Equipes.xlsx`, incluindo acentos e espaços:

| Equipe/troca | Cor | Cor Texto | Tipo |
| --- | --- | --- | --- |
| Canto | #00ff00 | #000000 | Equipe |

Com o tipo `Equipe`, o fundo é branco e a cor da equipe vai para a borda e os textos. Com qualquer outro valor, a cor preenche o fundo e a borda e os textos usam a `Cor Texto`.

### Personalizando o evento

O nome do encontro, a frase, o padroeiro, as imagens e as medidas ficam nas variáveis no início de `gerar_crachas.py`.

### Fontes

O layout original usa Comic Sans MS e More Sugar, que não acompanham o repositório por causa das licenças. Para reproduzi-lo, coloque `comic.ttf` e `MoreSugar-Regular.ttf` em uma pasta `fontes/`. Sem elas, o script tenta usar Arial ou DejaVu Sans do sistema e, se não encontrar nenhuma, avisa qual arquivo está faltando.

## Privacidade

`Pessoas.xlsx` e a pasta `crachas/` estão no `.gitignore`, para que dados de participantes não sejam enviados ao repositório.
