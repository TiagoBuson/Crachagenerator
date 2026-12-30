from PIL import Image, ImageDraw, ImageFont
from Pessoa import Pessoa
from Equipe import Equipe
import os

import openpyxl

# Caminhos (relativos à pasta do projeto)
BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(BASE, "imagens")
PASTA_FONTES = os.path.join(BASE, "fontes")
PASTA_CRACHAS = os.path.join(BASE, "crachas", "total")
PASTA_FOLHAS = os.path.join(BASE, "crachas", "mergedCrachas")
os.makedirs(PASTA_CRACHAS, exist_ok=True)
os.makedirs(PASTA_FOLHAS, exist_ok=True)

# Usa a lista real (Pessoas.xlsx, fora do Git) se existir; senão, a de exemplo
pessoas_path = os.path.join(BASE, "Pessoas.xlsx")
if not os.path.exists(pessoas_path):
    pessoas_path = os.path.join(BASE, "Pessoas.exemplo.xlsx")

FONTE_TEXTO = "comic.ttf"
FONTE_NOME = "MoreSugar-Regular.ttf"

def carregarFonte(arquivo, tamanho):
    # Procura na pasta fontes/, depois nas fontes do sistema, e por fim usa alternativas
    for fonte in (os.path.join(PASTA_FONTES, arquivo), arquivo, "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(fonte, tamanho)
        except OSError:
            continue
    raise SystemExit(f"Fonte não encontrada: coloque {arquivo} na pasta fontes/")

# Excel
workbookPessoas = openpyxl.load_workbook(pessoas_path)
sheetPessoas = workbookPessoas.active

workbookEquipes = openpyxl.load_workbook(os.path.join(BASE, "Equipes.xlsx"))
sheetEquipes = workbookEquipes.active

# Variaveis
iconP_path = os.path.join(PASTA_IMAGENS, "SantaJoanaDArc.png")
iconB_path = os.path.join(PASTA_IMAGENS, "SantaJoanaDArc.png")
logoVem_path = os.path.join(PASTA_IMAGENS, "logoVem.png")
height_cm = 6
width_cm = 9
size = (int(width_cm * 960 / 2.54), int(height_cm * 960 / 2.54))
icon_size = (768, 1278)
mancha1_size = (3030, 1890)
mancha2_size = (3030, 1890)
logoVem_size = (470, 398)
#mancha2_size = (101, 63)
border_width = 100
linha_width = 20
equipe_font_size = 200
nome_font_size = 300
nome_completo_font_size = 200
encontro_font_size = 100
frase_font_size = 100
padroeiro_font_size = 100
line_start = 160
line_end = size[0]/2
encontro = "XL VEM"
frase = "\"Eu não temo nada porque Deus está comigo!\""
nome_padroeiro = "Santa Joana D'Arc"

# Icone
iconP = Image.open(iconP_path)
iconP = iconP.resize(icon_size)
cor = (255, 0, 0, 128)  # Cor em RGBA (vermelho com 50% de opacidade)

iconB = Image.open(iconB_path)
iconB = iconB.resize(icon_size)

logoVem = Image.open(logoVem_path)
logoVem = logoVem.resize(logoVem_size)

# mancha1 = Image.open(mancha1_path)
# mancha1 = mancha1.resize(mancha1_size)

# mancha2 = Image.open(mancha2_path)
# mancha2 = mancha2.resize(mancha2_size)


# Gerar Objetos das Equipes
equipes = []
for i in range(2, sheetEquipes.max_row+1):
    equipe = Equipe(sheetEquipes.cell(row=i, column=1).value, sheetEquipes.cell(row=i, column=2).value, sheetEquipes.cell(row=i, column=4).value, sheetEquipes.cell(row=i, column=3).value)
    equipes.append(equipe)

def gerarCracha(nome, equipe, id, nomeCompleto):
    pessoa = Pessoa(nome, equipe, nomeCompleto)
    print(f'{id} - {pessoa.equipe.nome} - {pessoa.nome} - {pessoa.nomeCompleto}')

    # Imagem
    img = Image.new("RGB", size, "white" if equipe.type == 'Equipe' else equipe.cor)
    img.paste(iconP, (size[0]-icon_size[0]-border_width, size[1]-icon_size[1]-border_width), iconP)

    # Logo Vem
    img.paste(logoVem, (30+border_width, 30+border_width), logoVem)

    # # Mancha 1
    # camadaColorida = Image.new("RGBA", mancha1_size, equipe.cor)
    # mancha1_Colorida = Image.composite(camadaColorida, mancha1, mancha1)
    # img.paste(mancha1_Colorida, (size[0]-1500, -900), mancha1_Colorida)

    # # Mancha 2
    # mancha2_colorida = Image.composite(camadaColorida, mancha2, mancha2)
    # img.paste(mancha2_colorida, (-1000, size[1]-800), mancha2_colorida)

    draw = ImageDraw.Draw(img)

    # Borda
    draw.rectangle([(0, 0), (size[0]-1, size[1]-1)], outline="black", width=1)
    draw.rectangle([(1, 1), (size[0]-2, size[1]-2)], outline=equipe.cor if equipe.type == 'Equipe' else equipe.textColor, width=border_width)

    # Equipe
    equipe_font = carregarFonte(FONTE_TEXTO, equipe_font_size)
    equipe_size = draw.textlength(pessoa.equipe.nome, font=equipe_font)
    # print(f'Equipe Size: {equipe_size}')
    # print(f'Equipe Length: {equipe_length}')
    #equipe_location = (180, 150)
    equipe_location = ((size[0]-equipe_size-50-border_width), 150+border_width)
    draw.text(equipe_location, pessoa.equipe.nome, font=equipe_font, fill=pessoa.equipe.cor if pessoa.equipe.type == 'Equipe' else pessoa.equipe.textColor)
    equipe_box = draw.textbbox(equipe_location, text=pessoa.equipe.nome, font=equipe_font)
    # print(f'Equipe Box: {equipe_box}')

    # Linha
    #local_line_end = line_end
    #if equipe_length > line_end:
        #local_line_end = equipe_length + 40

    #line_location = [(line_start, equipe_location[1]+equipe_box[3]-equipe_box[1]+4+8), (local_line_end, equipe_location[1]+equipe_box[3]-equipe_box[1]+12)]
    #draw.line(line_location, fill=equipe.cor if equipe.type == 'Equipe' else equipe.textColor, width=linha_width)

    # Encontro
    encontro_font = carregarFonte(FONTE_TEXTO, encontro_font_size)
    encontro_size = draw.textlength(encontro, font=encontro_font)
    encontro_location = ((equipe_location[0]+equipe_size/2-encontro_size/2), equipe_location[1]+equipe_box[3]-equipe_box[1]-300)
    draw.text(encontro_location, encontro, font=encontro_font, fill=pessoa.equipe.cor if pessoa.equipe.type == 'Equipe' else pessoa.equipe.textColor)


    # Nome
    local_nome_font_size = nome_font_size
    nome_font = carregarFonte(FONTE_NOME, local_nome_font_size)
    # nome_size = draw.textsize(pessoa.nome, font=nome_font)
    nome_tamanho = draw.textbbox((0,0), nome, font=nome_font)
    nome_width = nome_tamanho[2]-nome_tamanho[0]
    nome_location = ((size[0]-nome_width-icon_size[0]-border_width+268)/2, 700)
    nome_box = draw.textbbox(nome_location, text=pessoa.nome, font=nome_font)

    #if nome_box[2] > size[0]-icon_size[0]:
        #pessoa.nome = pessoa.nome.replace(' ', '\n', 1)
        #nome_tamanho = draw.textbbox((0,0), nome, font=nome_font)
        #nome_width = nome_tamanho[2]-nome_tamanho[0]
        #nome_location = ((size[0]-nome_width)/2, 70)
        #nome_box = draw.textbbox(nome_location, text=pessoa.nome, font=nome_font)

    while nome_box[2] > size[0]-icon_size[0]+268 or nome_box[0] < border_width:
        local_nome_font_size = local_nome_font_size-10
        nome_tamanho = draw.textbbox((0,0), nome, font=nome_font)
        nome_width = nome_tamanho[2]-nome_tamanho[0]
        nome_location = ((size[0]-nome_width-icon_size[0]-border_width+268)/2, 700)
        nome_font = carregarFonte(FONTE_NOME, local_nome_font_size)
        nome_box = draw.textbbox(nome_location, text=pessoa.nome, font=nome_font)

    if pessoa.nome != 'NULL':
        draw.text(nome_location, pessoa.nome, font=nome_font, fill=pessoa.equipe.cor if pessoa.equipe.type == 'Equipe' else pessoa.equipe.textColor)

    # Nome Completo
    if pessoa.nomeCompleto:
        local_nC_font_size = nome_completo_font_size
        nC_font = carregarFonte(FONTE_NOME, local_nC_font_size)
        nC_tamanho = draw.textbbox((0,0), nomeCompleto, font=nC_font)
        nC_width = nC_tamanho[2]-nC_tamanho[0]
        nC_location = ((size[0]-nC_width-icon_size[0]+268)/2, nome_location[1]+nome_font_size+100)
        nC_box = draw.textbbox(nC_location, text=pessoa.nomeCompleto, font=nC_font)
    
        while nC_box[2] > size[0]-icon_size[0]+268 or nC_box[0] < border_width:
            local_nC_font_size = local_nC_font_size-10
            nC_tamanho = draw.textbbox((0,0), nomeCompleto, font=nC_font)
            nC_width = nC_tamanho[2]-nC_tamanho[0]
            nC_location = ((size[0]-nC_width-icon_size[0]+268)/2, nome_location[1]+nome_font_size+100)
            nC_font = carregarFonte(FONTE_NOME, local_nC_font_size)
            nC_box = draw.textbbox(nC_location, text=pessoa.nomeCompleto, font=nC_font)
        draw.text(nC_location, pessoa.nomeCompleto, font=nC_font, fill=pessoa.equipe.cor if pessoa.equipe.type == 'Equipe' else pessoa.equipe.textColor)

    # Frase do Padroeiro
    frase_font = carregarFonte(FONTE_TEXTO, frase_font_size)
    frase_tamanho = draw.textbbox((0,0), frase, font=frase_font)
    frase_width = frase_tamanho[2] - frase_tamanho[0]
    frase_height = frase_tamanho[3] - frase_tamanho[1]
    frase_location = (30+border_width, size[1]-300-frase_font_size)
    draw.text(frase_location, frase, font=frase_font, fill="black")

    # Nome do Padroeiro
    padroeiro_font = carregarFonte(FONTE_TEXTO, padroeiro_font_size)
    padroeiro_tamanho = draw.textbbox((0,0), nome_padroeiro, font=padroeiro_font)
    padroeiro_width = padroeiro_tamanho[2] - padroeiro_tamanho[0]
    padroeiro_height = padroeiro_tamanho[3] - padroeiro_tamanho[1]
    padroeiro_location = (frase_location[0], frase_location[1]+frase_height+30)
    draw.text(padroeiro_location, nome_padroeiro, font=padroeiro_font, fill="black")



    img.save(os.path.join(PASTA_CRACHAS, f"equipe{id}.png" if equipe.type == 'Equipe' else f"troca{id}.png"))

def mergeImgs(originFolder, dFolder, size):
    image_files = [f for f in os.listdir(originFolder) if f.endswith('.png')]

    image_dict = {}
    for file in image_files:
        filepath = os.path.join(originFolder, file)
        timestamp = os.path.getmtime(filepath)
        image_dict[filepath] = timestamp

    sorted_image_dict = {k: v for k, v in sorted(image_dict.items(), key=lambda item: item[1])}

    for i in range(0, len(image_files), 8):
        canvas_width = size[0] * 2
        canvas_height = size[1] * 4
        canvas = Image.new('RGB', (canvas_width, canvas_height), (255, 255, 255))

        for j in range(8):
            if i + j < len(image_files):
                image_path = list(sorted_image_dict.keys())[i + j]
                image = Image.open(image_path)
                row = j // 2
                col = j % 2
                x = col * size[0]
                y = row * size[1]
                canvas.paste(image, (x, y))

        canvas.save(f"{dFolder}/merged{i // 8}.png")
    
print("GERANDO CRACHÁS...")
equipeCracha = Equipe("Equipe", "#000000", 'Equipe')
for i in range(2, sheetPessoas.max_row+1):
    print(sheetPessoas.cell(row=i, column=2).value)
    if sheetPessoas.cell(row=i, column=2).value == None or sheetPessoas.cell(row=i, column=2).value == "": break

    for e in equipes:
        if sheetPessoas.cell(row=i, column=2).value == e.nome:
            equipeCracha = e

    if (equipeCracha != None):
        gerarCracha(sheetPessoas.cell(row=i, column=1).value, equipeCracha, i, sheetPessoas.cell(row=i, column=3).value)
        ultimoIndex = i


print("GERANDO CRACHAS RESERVAS")
for e in equipes:
    ultimoIndex = ultimoIndex + 1
    gerarCracha("", e, ultimoIndex, "")
    ultimoIndex = ultimoIndex + 1
    gerarCracha("", e, ultimoIndex, "")



mergeImgs(PASTA_CRACHAS, PASTA_FOLHAS, size)
