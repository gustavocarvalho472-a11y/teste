# Short em laço

Pedido do usuário: gatilho forte logo no início, e um fim que parece o começo, "aquela sensação de não acabar".

## Como terminar (o padrão agora)
No B4 o usuário viu o Short em laço puro no chat, onde ele não repete, e achou que "acabou com corte seco". Pediu para rever o final e **sempre chamar para se inscrever**. O padrão é:
1. Pergunta que pede uma palavra no comentário.
2. **"Subscribe, because the next video is about …"**: o motivo é o próximo tema, nunca só "inscreva-se". Botão vermelho grande com sininho, que "clica" na hora da fala.
3. Uns 2,3 s de botão na tela com a música **resolvendo** em acorde maior e se apagando.
4. Nos últimos 0,8 s a imagem se dissolve no fundo do primeiro quadro, então o recomeço continua sem pulo.

No `roteiro.py`: `LACO = True`, `FECHA = True`, `PAUSA = {última: 2.3}`. A cena modelo é `s13` em `dear-god/B4-giants/short/cenas.py`.

## Laço puro (só se ele pedir)
A **última** fala fica aberta e a **primeira** a completa:
> …and the next time you open Genesis six, remember: → *Two hundred women married fallen angels.*

Três coisas escondem a emenda, e o motor cuida delas quando `roteiro.py` tem `LACO = True`:
1. **Frase:** termina em dois-pontos, sem tom de despedida. Nada de "follow for more".
2. **Imagem:** a última cena desenha o mesmo fundo da primeira com `u = t − d`. Só o texto muda.
3. **Som:** as caudas do fim caem no começo, e um crescendo que morre em `T` explode no primeiro quadro.

## Roteiro
- 30 a 40 s em inglês, 12 a 17 falas. Abaixo de 35 s é melhor para o segundo giro.
- Primeira fala = a tese inteira do vídeo longo, com número ou choque, em menos de 3 s. O texto todo aparece no primeiro segundo, legível sem som.
- Depois, uma pergunta que a primeira frase deixou ("And the wives?"), uma falsa resposta, a virada, a dúvida A ou B.
- Uma cena a cada 1 a 3 s. Pausa só antes da virada.
- Peça uma palavra no comentário antes da última fala, nunca depois.
- O Short não resolve tudo: a resposta completa mora no vídeo longo ("Vídeo relacionado" no Studio).

## Short de curiosidade (pedido do usuário no B1)
Ele pediu "2 shorts, as partes mais curiosas, com uma edição que gere muita curiosidade". Um Short que resume o vídeo entrega a resposta e ninguém precisa do longo. Faça **dois por vídeo**, cada um com **uma** parte estranha, e termine numa pergunta aberta. Modelos: `dear-god/B1-moses/short1` e `short2`.

- **Mostre o que falta.** Três cartas lacradas no alto, abertas uma por vez (`carta_`, `fila`): quem viu duas espera a terceira.
- **Tarja que só sai na palavra falada** (`tarja`): o nome escondido no versículo, a palavra "LIAR", a dica final.
- **Uma imagem impossível num mundo só:** o penhasco com a câmera que cai e sobe atrás da luz que foge (`penhasco`, `tumulo`, `romano`). O formato vertical vira parte da história.
- **Tela partida** para dois lados que se contradizem (`_duplo`, `seta`).
- **Preto e silêncio antes da virada** ("and that one was… TRUE").
- Dê uma dica, nunca a resposta. O final tem o botão de inscrição e o cartaz do vídeo longo com play (`fim`, `cartaz`).
- `VEL_EN, VEL_PT = .98, 1.02` no `roteiro.py` deixa a fala mais viva. 40 s de fala é o teto.
- Silhueta preta de objeto comprido pode parecer outra coisa: acenda ou desenhe de novo.

## Fazer
Trabalhe em `P/short`, com os mesmos comandos: `dg P/short falas`, `kokoro pt`, `cortar`, `alinhar`, `cenas`, `tudo`. A arte é a mesma pasta do vídeo longo. São perto de 6 créditos de voz no modo diálogo: ainda assim, avise o custo.

Layout vertical 1080×1920: o texto mora entre y = 250 e y = 1400. Embaixo ficam título e botões do YouTube; à direita, abaixo de 900, os ícones. Largura útil 960. Estátua ocupa a metade de baixo.

`confere` diz se a emenda ficou limpa e transcreve a volta: leia essa linha e veja se a frase faz sentido inteira. `exemplo/A1/short` é o Short aprovado.
