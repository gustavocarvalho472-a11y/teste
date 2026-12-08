# Guia de estilo: identidade visual GODZEAL

Estudado em 3 vídeos do canal (transcrição + análise visual completa + frames reais das prévias do YouTube):

| Vídeo | Views | Duração | Família |
|---|---|---|---|
| Jesus wants you to know this. | 2 mi | 9:21 | Paisagem pastoral, Deus falando em 1ª pessoa |
| If you've fallen to lust again.. | 714 mil | 3:28 | **Documental + película** (a nossa) |
| Why You're Always Sad. | 9,9 mil (recente) | 14:26 | Cinematográfico: silhuetas, noite, Bíblia |

## O que é igual nos três (a identidade)
- **Cenas 100% de banco de imagens.** Zero IA, zero trecho de filme nos vídeos.
  (Só as miniaturas usam closes de filme.)
- **Metáfora, nunca literal:** o texto fala de pecado e a imagem mostra um idoso olhando o mar.
- **Corte seco, sem transição**, cenas de 3 a 6 s, velocidade normal (quase sem câmera lenta).
- **Legenda branca, sem contorno, centralizada**, 2 a 4 palavras por vez, trocando junto com a fala.
- **Luz quente:** fim de tarde, sépia, dourado. Grão, vinheta, imagem levemente mole.
- **Trilha:** piano ambiente melancólico, baixo. Narrador homem, grave, calmo, empático.

## As 3 famílias de cena (escolher uma por vídeo)
1. **Documental + película** (temas de queda, culpa, graça): gente comum de verdade, como um gari, um idoso sozinho,
   alguém dando comida a animais, crianças, pescadores, um artesão trabalhando, rua, mercado, barco.
   Rostos aparecem. Look `build/look_pelicula.txt` + moldura de fotograma com cantos arredondados + cintilação.
2. **Paisagem pastoral** (temas de paz, confiança, "carta de Deus"): campo de trigo, estrada de terra,
   trem no litoral, banco olhando o vale, ovelhas, drone sobre floresta, pessoa de costas na paisagem. Cenas de 4–10 s.
3. **Cinematográfico** (temas de disciplina, carne vs. espírito): silhuetas, quarto escuro, Bíblia em macro,
   adoração, trilha na montanha. Look `build/look.txt` (pretos esmagados, glow forte). `PELICULA = False`.

## Roteiro
- Abre na **2ª pessoa, no meio da dor** ("Você…"), em frases curtas.
- **Pergunta-âncora** que o espectador faz em silêncio ("Será que Deus ainda me quer?").
- Responde com **graça + um contraponto** (graça não é licença).
- Usa **imagens bíblicas rápidas** (a ovelha perdida, Lázaro, Pedro, o pródigo) mais do que versículos longos.
- Fecha com **chamado curto**.
- Formato que mais performa (2 mi): **Deus falando em 1ª pessoa** ("Meu filho, eu vejo você…").
- ⚠️ Escrever sempre do zero. Nunca traduzir frases do canal.

## Legenda (`pipeline.py`)
| | |
|---|---|
| Fonte | Inter Display Bold, tracking −1 |
| Tamanho | 64 px em 1080p (maiúsculas ≈ 4,3%) |
| Posição | centro exato (50%) |
| Sombra | muito leve: preta 25%, blur 6 (o canal quase não usa) |
| Destaque | 1 a cada ~3 blocos, Instrument Serif Italic 84 px |
| Quebra | na pontuação; nunca termina em "de/que/o…"; nunca parte o destaque |
| Caixa | como no texto: o pedaço do meio da frase começa minúsculo ("remember My words") |

## Escala
| Por vídeo de ~3min30 | |
|---|---|
| Cenas | ~48 do Pexels: **grátis** (com chave própria da API) ou 1 crédito vidIQ por busca |
| IA | **nenhuma** (opcional: Google Flow para 1 ou 2 cenas-assinatura) |
| Render | ~10 min |

Fluxo: `roteiro/plano.py` (texto + cena + busca) → baixar candidatos → `python3 pipeline.py contato`
→ escolher em `roteiro/clipes.csv` → `python3 pipeline.py edl` → `python3 pipeline.py render`.
Os clipes ficam em `clips_raw/` e viram biblioteca para os próximos vídeos.
