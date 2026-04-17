# Gerador de GIFs de Letras

Este projeto contém um script simples em Python para automatizar a criação de GIFs animados a partir de sequências de imagens PNG.

## 🚀 Funcionalidade

O script `create_gifs.py` percorre o diretório atual em busca de arquivos `.png`. Ele agrupa as imagens com base na primeira letra do nome do arquivo (ex: `a1.png`, `a2.png`, `a3.png` serão agrupados na letra 'a') e gera um GIF animado para cada grupo de letras encontrado.

### Como funciona:
1.  **Busca**: Localiza todos os arquivos `.png` no diretório.
2.  **Agrupamento**: Identifica a letra inicial de cada arquivo para criar sequências.
3.  **Ordenação**: Ordena os arquivos alfabeticamente para garantir que a animação siga a sequência correta (ex: `e1` $\rightarrow$ `e2` $\rightarrow$ `e3`).
4.  **Exportação**: Salva cada sequência como um arquivo `.gif` com a letra correspondente (ex: `e.gif`).

## 🛠️ Pré-requisitos

Você precisará do Python instalado e da biblioteca **Pillow** (PIL) para processamento de imagens.

Recomendamos o uso de um ambiente virtual (`.venv`) para manter as dependências isoladas:

```bash
# Criar o ambiente virtual
python -m venv .venv

# Ativar o ambiente
# No Linux/macOS:
source .venv/bin/activate
# No Windows:
.venv\Scripts\activate
```

Com o ambiente ativado, instale a dependência:
```bash
pip install Pillow
```

## 📖 Como usar

1. Coloque todas as imagens PNG que deseja transformar em GIF na mesma pasta que o script.
2. Nomeie as imagens começando com a letra que deseja no GIF, seguida de um número para definir a ordem (ex: `a1.png`, `a2.png`, `b1.png`, `b2.png`, etc).
3. Execute o script:

```bash
python create_gifs.py
```

## ⚙️ Configurações do GIF

Atualmente, o script está configurado com os seguintes parâmetros:
- **Duração**: 475ms entre os quadros.
- **Loop**: Infinito (`loop=0`).
- **Disposal**: Modo 2 (limpa o quadro anterior para evitar sobreposições).
