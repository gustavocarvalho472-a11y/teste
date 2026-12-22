"""Gera ROTEIRO.md (versão legível do script.py, com tese, ganchos, edição e fontes)."""
import re
import script

HEAD = """# Roteiro: "What Did Solomon Lose?"

Vídeo em inglês, próximo da série depois de "The Missing Years". São {n} falas e cerca de {w} palavras, uns 16 minutos.
Todo versículo entre aspas foi conferido com o texto da KJV (`check_kjv.py`). As palavras entre asteriscos aparecem em dourado.

Título sugerido: **King Solomon Never Lost His Wisdom. So What Did He Lose?**

## Tese, emoção e curiosidade

**Tese:** Salomão não perdeu a sabedoria. Ele perdeu a audição. Na primeira oração, pede um "coração que ouve" (1 Reis 3:9). O verbo hebraico *shama*, ouvir, volta em cada virada da história. Jesus é o Rei que ouviu até o fim.

**Emoção:** conhecer a Bíblia, saber o que é certo e notar que a voz de Deus virou ruído de fundo.

**Curiosidades que poucos conhecem:**
- O pedido famoso não foi "sabedoria". Em hebraico é *lev shomea*, um coração que ouve.
- Todo rei de Israel tinha de escrever a própria cópia da Lei e ler todos os dias (Deuteronômio 17:18-19). A Bíblia nunca diz se Salomão fez isso.
- Na segunda vez que Deus aparece, a Bíblia não registra resposta de Salomão. O assunto seguinte já é um acordo de cidades com o rei Hirão (1 Reis 9:10-11).
- O reino se divide porque o filho dele "hearkened not", não ouviu (1 Reis 12:15). É o mesmo verbo da oração do pai.
- O rei que salvou um bebê da espada terminou erguendo um santuário a Moloque, o deus ligado ao sacrifício de crianças.
- "Monte da Corrupção" é um trocadilho em hebraico com "Monte da Unção", o Monte das Oliveiras.
- O verbo da primeira oração aparece de novo no fim de Eclesiastes (*nishma*, 12:13).

## Resumo em português

1. **Abertura:** o homem mais sábio do mundo termina construindo um santuário a Moloque. Ele não perdeu a sabedoria. Então perdeu o quê?
2. **Peça o que quiser:** o sonho em Gibeão, o coração que ouve e as duas mães. Ele repete o que elas disseram antes de pedir a espada.
3. **O livro que ele tinha de copiar:** a Lei escrita pelo próprio rei, e as três coisas que ele não podia acumular.
4. **Oito vezes:** no templo ele pede oito vezes "ouve Tu nos céus". Deus responde "eu ouvi". Depois avisa, e a Bíblia não registra resposta.
5. **Mil vozes:** "Salomão amou o Senhor" e "Salomão amou muitas mulheres" usam o mesmo verbo. O amor dele mudou de lugar.
6. **O monte:** os altares de frente para o templo, e o bebê do começo.
7. **Avisado duas vezes:** Davi confessou. Salomão ficou em silêncio e tentou matar Jeroboão.
8. **O filho:** Roboão não ouve, e o reino se parte. Aqui vem a resposta: ele perdeu a audição.
9. **A última página:** Eclesiastes, o "rei velho e insensato que não aceita mais aviso", e a pergunta para os comentários: Salomão voltou?
10. **O mesmo monte:** Jesus sobe a mesma serra à noite e diz "não a minha vontade, mas a tua". Na transfiguração, o Pai diz: "a Ele ouvi".
11. **O outro nome:** Jedidias, "amado do Senhor". Depois Apocalipse 3:20, dito a uma igreja rica: "se alguém ouvir a minha voz".
12. **Desafio:** perguntar a quem te ama "o que você tenta me dizer e eu não ouço?" e comentar **LISTENING**. A tela final leva ao "The Missing Years".

## A edição: o que ele faz e o que vamos fazer melhor

Base: os quadros públicos de 6 vídeos do canal de referência, 3 por vídeo. Não consegui assistir ao vídeo inteiro por aqui, então não medi o tempo dos cortes.

| No canal de referência | No nosso |
|---|---|
| A imagem de fundo fica tão escura que some atrás do texto | A imagem fica clara; só há uma sombra macia atrás do texto |
| O mesmo fundo segura duas frases seguidas | Cada fala tem a sua imagem |
| Texto grande no centro, repetindo a narração | Texto na tela só para versículo, palavra em hebraico e virada |
| Azul e dourado do começo ao fim | A cor conta a história: ouro, brasa, cinza, noite azul, aurora |
| Frase de efeito escrita | Uma **linha de som** no rodapé: viva quando Salomão ouve, reta no silêncio, viva de novo no Getsêmani |
| Sem mapa nos quadros que vi | O **mapa do monte**, que volta mil anos depois com Jesus |

No áudio, a trilha vai abafando conforme ele deixa de ouvir, some no "And Solomon says…" e volta limpa no Getsêmani.

Os quadros de estilo estão em `estilo.jpg`. São quadros reais do motor de edição. Onde ainda falta imagem, a gravura de Salomão do Doré está de reserva.

## Cenas

- **Filmes mudos:** *Cabiria* (1914), com o templo de Moloque; *Os Dez Mandamentos* (1923), *Ben-Hur* (1925) e *Intolerância* (1916), com tronos, carros de guerra e banquetes; *O Rei dos Reis* (1927) para Jesus. São todos domínio público nos Estados Unidos. Nenhum take passa de 3 s, e as cenas de *Cabiria* com crianças ficam de fora.
- **Arte antiga:** Doré, Dürer, Rembrandt, Lucas van Leyden, Bramer e gravuras dos museus Met e Cleveland, em domínio público.
- **IA:** 7 imagens que a arte antiga não tem, e a thumb. O pedido está em `PROMPT_IMAGENS.md`.

## Ganchos

**A: a sabedoria ficou** (aprovado; é o que está no roteiro)

**B: o segundo nome** e **C: o monte** viraram o final e o clímax do vídeo.

## O que é fato e o que é interpretação

- **A Bíblia diz:** ele construiu os altares, foi avisado duas vezes e tentou matar Jeroboão.
- **A Bíblia não diz:** que ele queimou crianças, que deixou de copiar a Lei ou que se arrependeu. A narração fala isso com todas as letras.
- **Interpretação:** "ele perdeu a audição" é a leitura do vídeo, apoiada no verbo *shama*. Os casamentos como tratados são a explicação mais comum ("probably").
- **Autoria de Eclesiastes:** a tradição ouve Salomão; muitos estudiosos datam o livro mais tarde. O roteiro diz as duas coisas.
- **O monte:** a tradição identifica o "Monte da Corrupção" com o Monte das Oliveiras. O texto fala em "mesma serra", não no mesmo ponto exato.
- **Isaías 50:5:** é apresentado como leitura cristã ("Christians have always heard Jesus in these words").

## Fontes

- Texto hebraico (1 Reis 3:3, 3:9, 9:3, 11:1, 12:15; Eclesiastes 12:13; 2 Samuel 12:25): https://www.sefaria.org/I_Kings.3.9
- "Coração que ouve" nas traduções: https://tips.translation.bible/tip_verse/1kgs-39/
- 2 Reis 23:13, com a nota sobre o trocadilho e a Mishná Middot 2:4: https://www.sefaria.org/II_Kings.23.13
- Monte da Corrupção como Monte das Oliveiras (ISBE): https://www.biblestudytools.com/encyclopedias/isbe/corruption-mount-of.html
- O rei e a cópia da Lei: https://biblehub.com/commentaries/deuteronomy/17-18.htm
- KJV: Project Gutenberg, https://www.gutenberg.org/ebooks/10

## Roteiro completo
"""

out = [HEAD.format(n=len(script.B), w=sum(len(re.findall(r"[\w'’]+", x["t"])) for x in script.B)), "\n### Abertura\n"]
for x in script.B:
    c = x["card"]
    k = c[0] if c else None
    if k == "chapter":
        out.append(f"\n### {c[1]} · {c[2].capitalize()}\n")
    ref = ""
    if k == "verse":
        ref = f"  _({c[2].title()})_"
    elif k == "ref":
        ref = f"  _({c[1].title()})_"
    elif k == "title":
        ref = f"  **[título na tela: {c[1]}]**"
    elif k == "word":
        ref = f"  **[na tela: {c[1]} · {c[2]} · {c[3].lower()}]**"
    elif k == "number":
        ref = f"  **[na tela: {c[1]}]**"
    elif k == "punch":
        ref = f"  **[na tela: {c[1]}]**"
    elif k == "pair":
        ref = "  **[os dois versículos lado a lado]**"
    elif k == "hill":
        ref = "  **[mapa do monte]**" if c[1] == 1 else "  **[o mesmo mapa, à noite]**"
    elif k == "wave":
        ref = "  **[a linha de som ocupa a tela]**" if x["h"] != 0 else "  **[a linha de som fica reta; silêncio total]**"
    elif k == "endscreen":
        ref = "  **[tela final: The Missing Years]**"
    out.append(f"- {x['t']}{ref}")
open("ROTEIRO.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ROTEIRO.md", len(script.B))
