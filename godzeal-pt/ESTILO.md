# Guia de estilo: vídeos no visual GODZEAL

Medido no vídeo de referência "Why You're Always Sad." (GODZEAL, 14:26), pela transcrição
e por uma análise visual quadro a quadro. Vale para todo vídeo do canal. Só o roteiro muda.

## Roteiro (a fórmula)
1. **Gancho em 2ª pessoa (0–20 s):** descreve a situação do espectador sem rodeio ("Você prometeu…", "Você sabe que…").
2. **Virada:** "Deixa eu te dizer uma coisa." Nomeia a mentira por trás da dor.
3. **Versículo + leitura lenta:** "Romanos 8:1 diz: …" e logo depois "Repara no que esse versículo diz. Ele não diz X. Ele diz Y."
4. **Uma história bíblica** contada em frases curtas, uma imagem por frase.
5. **O contrapeso:** "Mas escuta: isso não é permissão…" (graça sem licença).
6. **Passos práticos** no imperativo, em frases de 2 a 6 palavras.
7. **Fechamento emocional:** promessa + chamado curto ("Levanta. Volta para casa.").

Ritmo: ~2 palavras por segundo na narração. Um bloco de tela tem de 5 a 15 palavras e dura de 2,2 a 7 s.

## Legenda
| | |
|---|---|
| Fonte | **Inter Display Bold**, tracking −2 |
| Destaque | 1 palavra-chave por bloco em **Instrument Serif Italic** (96 px), sem negrito |
| Tamanho | 74 px em 1080p (maiúsculas ≈ 4,8% da altura) |
| Cor | branco puro, sem contorno |
| Sombra | camada separada: preta 40%, deslocada 2 px, blur 6 (a letra continua nítida) |
| Posição | centro, y = 45% da altura |
| Ritmo | pedaços de 1 a 4 palavras, um por vez; corte seco + fade-in de 120 ms |
| Quebra | sempre na pontuação; nunca termina em "de/que/o/para…"; nunca parte o destaque |

## Cenas
- **Corte a cada 2,5–4 s**, uma cena por bloco, sem transições, sem telas pretas.
- **Ninguém de frente:** silhuetas, pessoas de costas, mãos, perfis na sombra.
- **Dois climas de luz:** fim de tarde laranja (graça, esperança) e noite azul fria (culpa, queda).
- Câmera lenta e push-in suave; close de mãos na Bíblia nos versículos.
- **Origem:** cenas genéricas (natureza, silhuetas, Bíblia, oração) vêm do **Pexels**: grátis, uso comercial liberado, sem Content ID.
  Cenas específicas (personagens bíblicos, celular às 2h) são **geradas por IA**, com o sufixo de estilo de `roteiro/plano.py`.

## Cor (`build/look.txt`)
Sombras azul-petróleo, meios-tons e realces quentes, pretos esmagados, saturação 1,15.
Glow só nas áreas claras (as luzes "vazam"), imagem levemente mole, vinheta e grão de película aplicado por último, sobre tudo.

## Escala
| Por vídeo de ~3min30 | |
|---|---|
| Cenas de IA | ~15 × 24 créditos ≈ 360 |
| Buscas no banco | ~35 × 1 crédito ≈ 35 |
| Render | ~10 min nesta máquina |

- **Biblioteca reaproveitável:** cada clipe baixado ou gerado fica em `clips_raw/` com nome descritivo.
  Cenas de Pedro, do filho pródigo, da cruz e de oração servem para dezenas de vídeos, então o custo cai a cada vídeo.
- **Por que não clipes de filme do Pinterest/TikTok:** o GODZEAL às vezes usa cenas de filmes (a miniatura deste vídeo é de um).
  Em escala, isso gera reivindicações de Content ID e risco de desmonetização por "conteúdo reutilizado".
  Banco livre + IA própria deixa o canal monetizável e sem dono de direitos no caminho.
