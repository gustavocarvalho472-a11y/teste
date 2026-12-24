"""Gera ROTEIRO.md (versão legível do script.py, com tese, ganchos, edição e fontes)."""
import re
import script

HEAD = """# Roteiro: "The Birthday That Split Time" (especial de Natal)

Vídeo em inglês, {n} falas e cerca de {w} palavras, mais de 30 minutos.
Os versículos entre aspas foram conferidos com a King James (`check_kjv.py`). As palavras entre asteriscos aparecem em dourado.

Título sugerido: **✝️ Why Is It 2026? The Birthday That Split Time in Two**

## Tese

O número que o mundo escreve todo dia conta a partir de um nascimento. O monge que criou essa conta, Dionísio, o Pequeno (525), explicou em uma carta por que fez isso: para que "o começo da nossa esperança" fosse conhecido e "a paixão do nosso Redentor" brilhasse com mais clareza. O calendário aponta para o berço **e** para a cruz. Isaías tinha visto os dois 700 anos antes.

## Resumo em português

1. **Abertura:** "2026 anos desde o quê?" Um monge se recusa a escrever o nome do imperador que queimava Bíblias. A carta dele tem dois motivos, e o segundo só é revelado perto do fim.
2. **A promessa:** Gênesis 3:15, Abraão, o cordeiro, a porta com sangue, Davi, Belém. Três palavras: cordeiro, sangue, madeira.
3. **Isaías:** o profeta perdoado que viu a virgem, o menino e as feridas. O rolo de Isaías achado em 1947 é cerca de cem anos mais velho que Jesus.
4. **O silêncio e a pedra:** em 9 a.C. a província da Ásia mudou o ano-novo para o aniversário de Augusto, chamado de "salvador" e "boas-novas". Palavras certas, bebê errado.
5. **Maria e José:** o que custou dizer sim, e o nome: "ele salvará o seu povo dos seus pecados".
6. **A noite:** a porta fechada, o choro, a mão do bebê, os pastores, a mirra.
7. **Que dia foi?** A Bíblia não diz. Até o ano está errado por pouco. Mesmo assim, o mundo inteiro conta a partir dele.
8. **O Cordeiro:** João Batista, o rolo de Isaías em Nazaré, João 3:16.
9. **O cálice:** a ceia, o Getsêmani, e o "faça-se" de Maria na boca do Filho.
10. **A cruz, linha por linha:** Isaías 53 ao lado dos evangelhos. A mão do bebê e a mão no madeiro. "Está consumado."
11. **O terceiro dia:** os panos, a pedra, Emaús, a cicatriz que ele guardou.
12. **Os que viram:** Pedro, Paulo, os quatro evangelhos, o etíope lendo Isaías 53, e Diocleciano queimando as Escrituras.
13. **A carta:** o monge para a pena no ar, e a frase inteira é lida.
14. **Branco como a neve:** o que o sangue fez. Isaías 1:18, o versículo de Natal que ninguém lê no Natal.
15. **De quem é o ano?** Convite, oração e desafio: ler Lucas 2 e Isaías 53 antes dos presentes e comentar **IMMANUEL**.

## O que é fato e o que é interpretação

- **O dia do nascimento não está na Bíblia.** O registro claro mais antigo de 25 de dezembro é um calendário romano de 354.
- **O ano:** Herodes morreu, para a maioria dos historiadores, em 4 a.C. Por isso Jesus deve ter nascido alguns anos antes do "ano 1".
- **"O mundo todo":** existem outros calendários (judaico, islâmico, chinês), e o vídeo diz isso. O que quase todos têm em comum é o número do ano civil.
- **Isaías 7:14:** o vídeo reconhece que o rei Acaz teve um sinal para a época dele e que *almah* quer dizer "moça". *Parthenos* (virgem) é a escolha da tradução grega, feita por judeus antes de Maria.
- **Pedro e Paulo:** a morte dos dois vem da tradição da igreja antiga, e o texto diz isso. A de Tiago está em Atos 12:2.

## Fontes

- Carta de Dionísio, o Pequeno: https://www.tertullian.org/fathers/dionysius_exiguus_easter_01.htm
- Inscrição de Priene (9 a.C.): https://en.wikipedia.org/wiki/Priene_calendar_inscription
- Rolo de Isaías: https://en.wikipedia.org/wiki/Isaiah_Scroll
- O dia 25 de dezembro: https://library.biblicalarchaeology.org/article/calculating-christmas/
- Diocleciano e o edito de 303: https://www.historytoday.com/archive/months-past/diocletians-great-persecution
- KJV: Project Gutenberg, https://www.gutenberg.org/ebooks/10

Vídeos de referência (estrutura e referências bíblicas, sem copiar texto nem imagem):
- "Why the Christmas Story Doesn't End in the Manger", God Nearby: https://www.youtube.com/watch?v=_60snsG3yDI
- "The Birth of Jesus Christ: God's Everlasting Love", Infinite Faith Stories: https://www.youtube.com/watch?v=S_egtICrAlQ
- "Cada Profecia do Antigo Testamento Sobre Jesus", Aquarela Sagrada: https://www.youtube.com/watch?v=lbzr-LMBSco
- "Jesus' Birth Prophecies", The Dark Side of Faith: https://www.youtube.com/watch?v=MOVCtWcvF9U
- "Origins of BC and AD", Patristix: https://www.youtube.com/watch?v=rRJ3G_JQrdI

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
        ref = f"  **[título na tela: {c[1].replace(chr(124), " ")}]**"
    elif k == "word":
        ref = f"  **[na tela: {c[1]} · {c[2]} · {c[3].lower()}]**"
    elif k in ("bigyear", "quote", "triad"):
        ref = "  **[na tela: %s]**" % " · ".join(str(z).strip("…") for z in c[1:])
    elif k == "number":
        ref = f"  **[na tela: {c[1].replace(chr(124), " ")}]**"
    elif k == "punch":
        ref = f"  **[na tela: {c[1].replace(chr(124), " ")}]**"
    elif k == "pair":
        ref = "  **[os dois versículos lado a lado]**"
    elif k == "endscreen":
        ref = "  **[tela final: The Missing Years]**"
    out.append(f"- {x['t']}{ref}")
open("ROTEIRO.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ROTEIRO.md", len(script.B))
