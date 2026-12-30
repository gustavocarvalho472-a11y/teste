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

    node colagem.js saida-colagem

Carrossel de ano novo em colagem. `fila.json` traz os posts de imagem com data, hora e legenda.
As fotos recortadas em `colagem/` vêm do Burst (Shopify), com uso comercial liberado.
As fontes Inter Tight e Pinyon Script usam a licença SIL OFL 1.1.

    node pintura.js saida-pintura

Versão em pintura digital do slide 1. A imagem de fundo foi gerada por IA; o texto é aplicado pelo script.
As fontes Anton e Protest Revolution usam a licença SIL OFL 1.1.
