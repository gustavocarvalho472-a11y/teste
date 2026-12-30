# Visual

## Cena
```python
from pecas import *
def c12(c, t, d):          # c = tela, t = segundos desde o corte, d = duração da cena
    k = tk(12)             # quando a palavra-chave é dita
    fundo(c, 'vermelho', t, 1.1)
    pal(c, L('GIANTS', 'GIGANTES'), 960, 560, 420, 1700, t, k, 'c')
    est(c, 'g_colosso', 960, 1500, 1130)
CENAS = [c0, …, c12]       # na ordem do roteiro
```
Tela 1920×1080 (Short: 1080×1920). `L(en, pt)` escolhe a língua.

**Tempo, sempre da voz:** `ts(i, n)` início da frase n · `te(i, n)` fim · `tk(i, k)` palavra-chave k · `kw(i, 'word', 'palavra', n)` qualquer palavra (n = ocorrência) · `OFF[i]` início da fala. Segundo escrito à mão quebra na outra língua.

**Curvas:** `pr(t, t0, dur)` progresso 0 a 1 · `expo` chega rápido e assenta · `cub` suave · `back` passa do ponto e volta · `mix(a, b, p)`.

## Peças
| Peça | Uso |
|---|---|
| `pal(c, s, x, y, tam, larg_max, t, t0, al, cor, foil=, sai=)` | palavra gigante que nasce fina e engrossa em t0; `y` é a linha de base |
| `peq(c, s, x, y, t, t0, tam, peso)` | linha de apoio |
| `dz(c, t, i, n, x, y, tam, larg)` | a frase n falada, palavra a palavra (tipografia cinética) |
| `verso(c, t, i, 0, len(VOZ[i]['words']), x, y, tam, larg)` | citação serifada que acende com a voz |
| `fonte(c, t, 'GENESIS 6:4', 'B', x, y)`, `selo(c, 'E', x, y, p)` | referência e selo: B, E, H, T |
| `capa(c, t, n, artigo, título, sub, fundo, cor, estátua)` | cartela de capítulo |
| `tela_final(c, t, pergunta, estátua)` | moldura do próximo vídeo |
| `est(c, nome, x, base, altura, escuro=, corte=, esp=)` | estátua recortada; `corte=.8` esconde pedestal; `esp` espelha |
| `papel(c, nome, x, y, w, h, giro, p)` | obra em papel rasgado |
| `pint(c, nome, t)`, `cover`, `video(c, nome, t)` | imagem e vídeo em tela cheia |
| `corta` pincelada · `risco` círculo à mão · `carimbo` · `grava` texto na pedra · `icone` · `cartela` cartão · `pontos`, `grade` · `elo` corrente · `janela` divide a tela | |
| `fundo`, `glow`, `shade(c, lado, força)`, `rays`, `poeira`, `feixe`, `arcos`, `halo`, `rule` | atmosfera |

Fundos: `brasa vinho noite areia oxido indigo pedra papel vermelho`. O acabamento (grão, fibra, vinheta, luz) entra sozinho em todo quadro.

**Cores:** INK #0C0506, IVORY #FBF1DC (texto), VERM #EE4420 (choque), GOLD #F5B53C e `foil=True` (revelação), OX #4A0C16, LAPIS #1B2A8C, FOIL #FFE6A3. Fundo escuro pede IVORY; fundo claro (areia, papel, pedra) pede #2A0A08 ou #7E1210.

## Que cena do A1 abrir para cada ideia
Em `exemplo/A1`: `cenas1.py` tem 0 a 14, `cenas2.py` 15 a 39, `cenas3.py` 40 a 74.

| Quero… | Cena |
|---|---|
| Abrir o vídeo: vídeo, corte seco, palavra caindo | 0, 1 |
| Número que se forma com pontos | 2, 34, 39 |
| Lista que enche e deixa um vazio | 3, 4, 13, 21, 23, 36 |
| Cartela de título e de capítulo | 6, 67; 7, 15, 30, 40, 47, 61 |
| Versículo ou citação | 8, 37, 41, 44, 51, 57 |
| Três palavras, uma por corte, cada vez maior | 9, 45 |
| Dois lados em disputa | 10, 14, 20, 43, 56, 63, 72 |
| Mapa, diagrama, linha do tempo | 15, 17, 19, 42 |
| Quatro personagens em colunas | 31 a 35 |
| Escala: algo cresce até sair do quadro, ou encolhe | 26, 28 |
| Lista que se apaga até o preto | 48, 50 |
| Revelação grande | 51, 62, 70 |
| Comparar letras de duas línguas | 64 |
| Emoção, imagem calma | 24, 46, 59, 66, 69, 71 |
| Tela final | 74 |

## O que o B4 acrescentou
O B4 inteiro está em `dear-god/B4-giants/` no repositório (86 cenas em `cenas1.py` a `cenas4.py`). As peças abaixo moram em `b4.py`: copie esse arquivo para o vídeo novo e importe `from b4 import *`.

| Quero… | Peça ou cena |
|---|---|
| Água viva, com a estátua saindo dela | `agua(c, t, y)`, `gig(…)`, cena 1; olho aceso com `olho(…)` |
| Gente em silhueta: fila andando, tremendo, um contra três | `homem`, `duna`, `yduna`, cenas 2, 41, 75 |
| Grego com acento | `antigo(c, s, x, y, tam, 'grego')`. Para hebraico, use `hebraico.py`, abaixo |
| Página com uma linha arrancada; duas colunas, uma com tarja | cenas 4, 45, 48 |
| Lista numerada de teorias, cada uma com cor própria | cenas 15 a 25 |
| Mesma imagem que volta com outro sentido | cenas 33 e 74 (três irmãos), 37 e 66 |
| Texto por cima da imagem que continua legível | `faixa(…)` em `cenas2.py` |
| Nome atrás do busto, com contorno onde a cabeça cobre | `calebe_(…)` em `cenas2.py` |
| Palavra que vira pó | `po(…)` em `cenas4.py`, cena 80 |
| Régua de altura, comparação de tamanhos | cenas 52 e 53 |

## O que o B1 acrescentou (vídeo de 30 min, 137 cenas)
Está em `dear-god/B1-moses/`. As peças moram em `b1.py` (desenho) e `extra.py` (imagens derivadas das gravuras, feitas uma vez para o `cache/`). Copie as que servirem.

| Quero… | Peça ou cena |
|---|---|
| Mapa em relevo com câmera, rio e alfinete | `mapa`, `cam_mix`, `ponto`, `alfinete`, `nome`; cenas 2, 65, 120 e 125. Perto da borda, `mapa` espelha a imagem para não abrir buraco |
| Mão de sombra e mão de luz a partir da mesma gravura | `negra(…)` e `deluz(…)` em `extra.py`; `mao_`, `fig(c, 'x_mao2', …)`. A `mao_d` crua acaba num pulso cortado: use `x_mao2`, com o braço saindo pela borda |
| Corpo em linho sobre a rocha, sem nada mórbido | `corpo(c, x, y, w)`, `abismo`; cenas 3, 100 e as capas |
| Gente de luz, multidão ajoelhada, serpente, balança, véu, tumba | `deluz_`, `multidao`, `serp`, `balanca`, `veu_`, `tumba` |
| Resumo do vídeo em quadros lado a lado | `_quadro(…)`, cena 110 |

- **Vídeo longo tem buraco no meio da cena.** A folha `cenas` só mostra o fim de cada frase. Rode também `dg P meio en conferir/x.png a b`: se nada muda por mais de 2 s, entra uma palavra ou uma imagem da própria fala. No B1 foram 5 cenas.
- Acento de maiúscula em português (É, Ú, Ó) sobe e encosta na linha de cima: dê 40 px a mais ou diminua a linha.
- Texto desenhado antes de `shade` sai apagado: sombra primeiro, letra depois.
- O fundo `indigo` tem um clarão no alto à esquerda. Texto marfim ali pede `shade` no canto.
- Aspas grandes do `verso` precisam de margem: com x menor que 150 elas invadem o texto de cima.
- Grego com acento em Montserrat falha: `font/grego.ttf` do B1 é um recorte só com as letras usadas.

## Hebraico que se monta e se desmonta
O usuário pediu: "na edição você coloca o texto hebraico, vai destrinchando". A peça está em `toolkit/hebraico.py` (`from hebraico import *`) e os exemplos em `dear-god/B1-moses/cenas_heb.py`. Ela posiciona vogais e pontos certo, coisa que `antigo` não faz.

| Quero… | Peça | Exemplo |
|---|---|---|
| Palavra que se escreve, contorno e depois tinta | `heb(c, s, x, y, tam, p=pr(t, t0, 1.2), foil=True)` | todas |
| Abrir a palavra em pedaços com o significado embaixo | `desmonta(...)`, ou `heb(vaos=…, cores=…)` + `rotulo(...)` | `h_enterrou` |
| Versículo inteiro acendendo da direita para a esquerda | `hverso(c, t, versiculo, tempos, xr, y, tam, maxw)` | `h_verso` |
| Raiz que muda de palavra: as letras viajam | `heb` devolve a caixa de cada letra | `h_eco` |
| A palavra vira objeto (ponte, muro) | `h_atravessar`, `h_muro` | |
| Palavras-guia do vídeo no rodapé | `fio4(c, t, n, t0)`; troque `GUIA` em cada vídeo | `h_atravessar` |

Regras: letra 0 é a da direita. A palavra em português ou inglês fica do lado oposto, com pelo menos 40 px de folga. Uma palavra hebraica por ideia, sempre com o som e o sentido juntos: quem assiste não lê hebraico, ele **vê** a letra se mexer. A mesma raiz tem a mesma cor e a mesma nota musical no vídeo inteiro.

## Arte
- `obras.py` do modelo explica o formato. O acervo (`toolkit/acervo.json`) já traz estátuas `m_*` mulheres, `a_*` anjos, `g_*` gigantes e homens, `s_*` sereias, e gravuras.
- Busque pelo que o museu cataloga, em inglês: "marble head bearded man", "Moses", "deluge", "Palmyra funerary relief". Rosto inteiro, luz lateral e fundo liso recortam melhor.
- Gravura aceita rampa de cor (`noite sangue lapis ouro velino`), que faz obras de séculos diferentes parecerem do mesmo filme.
- Vídeos: Pexels, com crédito na descrição. `vidiq_find_broll` acha links e custa 1 crédito por busca. Uns 10 por vídeo longo bastam: vídeo, imagem e motion alternados.
- **Não repita as protagonistas do A1** (m_rosto, a_perfil, s_espelho) como rosto principal de outro vídeo: cada um precisa do seu.

## Ritmo
- Algo muda a cada 2 a 4 s: corte, palavra, luz ou objeto. Nunca só o texto trocando.
- Alterne escala (rosto enorme, depois ponto pequeno), claro e escuro, cheio e vazio.
- O vazio é recurso: depois de três cenas cheias, uma palavra no preto pesa mais.
- Palavra atrás da estátua dá profundidade, desde que ela ainda se leia.

## O que olhar na folha
Texto cortado ou encostado na borda (deixe 60 px) · rosto em cima da palavra a ponto de não se ler · duas palavras no mesmo lugar · marrom sobre marrom, vinho sobre preto · pedestal ou suporte de museu aparecendo · frase que não some quando a próxima entra · cena parecida com a anterior. Miniatura de 512 px que não se lê é celular que não se lê.
