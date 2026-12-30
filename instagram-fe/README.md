# Posts de fé para o Instagram

- `semana-NN.json`: frases, versículos e legendas da semana (6 por dia)
- `gerar.py`: cria os JPEGs 1080x1350 e a `agenda.json` com data, hora e legenda

    python3 gerar.py semana-01.json saida --biblia pt_acf.json

O texto dos versículos vem do arquivo da Bíblia (ACF, github.com/thiagobodruk/bible), nunca é digitado à mão.
Precisa de Pillow e das fontes Liberation Serif e Nimbus Sans (`apt install fonts-urw-base35`).

## Reels

    python3 reels.py reels-01.json saida-reels

Vídeos estáticos de 7 s, sem som: a música é escolhida no aplicativo do Instagram.
A fonte em `fontes/` é a Source Serif 4 (licença SIL OFL 1.1).

## Virada e fila

    node virada.js saida-virada

Carrossel de ano novo em ilustração vetorial própria. `fila.json` traz os posts de imagem com data, hora e legenda.
A fonte Crimson Text também usa a licença SIL OFL 1.1.
