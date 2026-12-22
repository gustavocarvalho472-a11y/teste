"""Gera ROTEIRO.md (versão legível do script.py, com tese, ganchos e fontes)."""
import re
import script

HEAD = """# Roteiro: "The Missing Years" (o que Jesus fez dos 12 aos 30)

Vídeo em inglês, próximo da série depois de "Who Is Jesus?". São {n} falas e cerca de {w} palavras, uns 13 minutos.
Versículos da KJV, conferidos um a um com o texto original (`check_kjv.py`). As palavras entre asteriscos aparecem em dourado.

## Tese, emoção e curiosidade

**Tese:** o Pai disse "em quem me comprazo" (Mateus 3:17) antes do primeiro milagre (João 2:11). Os 18 anos escondidos não foram vazios. Eram justamente o que o céu estava olhando.

**Emoção:** sentir que ficou para trás. Quem trabalha, cuida, ora, e ninguém percebe.

**Curiosidades que poucos conhecem:**
- Em 1894 um viajante russo publicou um livro dizendo que Jesus estudou na Índia. No ano seguinte, um professor foi ao mosteiro e leu o livro para o lama. A resposta: "Mentiras, mentiras, mentiras, nada além de mentiras!"
- Séforis, a uns 6 km de Nazaré, foi queimada pelos romanos e o povo virou escravo, por volta da época em que Jesus nasceu. Tudo começou com um homem que quis ser rei. Os Evangelhos nunca citam a cidade.
- Justino Mártir, por volta do ano 155, diz que Jesus fazia "arados e jugos". Depois Ele diria: "o meu jugo é suave".
- No deserto, o diabo repete a voz do rio, mas deixa de fora uma palavra: "amado". É a palavra que o vídeo pede no comentário.

## Resumo em português

1. **Abertura:** 18 anos de silêncio, a voz no rio e a pergunta "satisfeito com o quê?".
2. **O menino no templo:** Ele já sabe quem é, e mesmo assim volta para casa e obedece a um carpinteiro.
3. **Índia, Inglaterra e os pássaros de barro:** as teorias, e por que caem.
4. **Pergunte aos vizinhos:** o povo de Nazaré sabia a profissão e o nome dos irmãos dEle. Ele nunca saiu de lá, e ninguém percebeu quem Ele era.
5. **O carpinteiro:** a cidade queimada, os jugos e "vinde a mim".
6. **A cadeira vazia:** José some da história. Jesus pode ter sustentado a casa e enterrado o pai.
7. **Por que 30?** José do Egito, Davi e Moisés também tiveram anos escondidos.
8. **A voz e a palavra que falta:** Deus diz "Filho amado"; o diabo diz só "se és Filho... prove".
9. **A sua Nazaré:** escondido não é desperdiçado. O evangelho em Efésios 1:6: aceitos no Amado.
10. **Desafio:** fazer um bem que ninguém vai saber, ler Lucas 2:40 a 4:30 e comentar **BELOVED**. A tela final leva ao "Who Is Jesus?".

## Ganchos (escolha um)

**A: "satisfeito com o quê?"** (minha recomendação; é o que está no roteiro abaixo)

> Jesus lived about thirty-three years. The Bible is silent about eighteen of them. No miracle. No sermon. No crowd. He's twelve years old, sitting in the temple. You turn the page. And He's thirty. He walks into a river. The heavens open. And a voice says: “This is my beloved Son, in whom I am well pleased.” He hasn't healed anyone. He hasn't called one disciple. So pleased with what?

Em português: a Bíblia se cala sobre 18 anos de Jesus. Aí o céu se abre e o Pai diz que está satisfeito com Ele, antes de qualquer milagre. Satisfeito com o quê?

**B: o monge do Himalaia** (o mais investigativo)

> In 1894, a Russian traveler announced that he had found the missing years of Jesus, in a monastery in the Himalayas. The book went through edition after edition. One year later, a professor climbed to the same monastery, sat down with the chief lama, and read him the book. The old man listened. And then he burst out: “Lies, lies, lies, nothing but lies!” So where was Jesus for eighteen years?

Em português: um russo diz ter achado os anos perdidos de Jesus num mosteiro. Um professor vai conferir, e o monge grita: "Mentiras!".

**C: os vizinhos de Deus** (o mais emocional)

> For almost thirty years, God lived next door to them. He walked their streets. He ate at their tables. His own brothers shared a roof with Him. And when He finally stood up in the synagogue and told them who He was, they tried to throw Him off a cliff. How do you live next to God for thirty years, and never notice?

Em português: Deus morou ao lado deles por quase 30 anos, e quando Ele disse quem era, tentaram jogá-lo de um penhasco (Lucas 4:29). Como não perceberam?

Com B ou C, só mudam as primeiras falas. De "The real answer is stranger" em diante, o roteiro é o mesmo.

## Cenas de filme

From the Manger to the Cross (1912), filmado no Egito e na Palestina, em domínio público e sem marca d'água: as pirâmides, a estrada de Nazaré, a caravana, o portão de Jerusalém, o menino no templo e o jovem Jesus carregando uma viga, com a sombra de uma cruz no chão. The King of Kings (1927) entra nas cenas de Jesus adulto. Nenhum take passa de 3 s.

## O que é fato e o que é suposição

O roteiro separa as duas coisas na própria narração:
- **Não sabemos:** se Jesus trabalhou em Séforis ("we don't know") e quando José morreu ("the Bible doesn't tell us").
- **Tradição antiga:** os arados e jugos vêm de Justino, não da Bíblia ("if Justin is right").
- **Irmãos de Jesus:** o texto usa as palavras de Marcos 6:3, sem entrar na discussão entre católicos e protestantes.

## Fontes

- Josefo, Antiguidades 17.271-272 e 17.289 (Séforis) e 18.27 (Antipas), trad. Whiston: https://lexundria.com/j_aj/17.289/wst
- Justino Mártir, Diálogo com Trifão 88: https://www.newadvent.org/fathers/01286.htm
- Evangelho da Infância de Tomé, cap. 2 a 4: https://www.newadvent.org/fathers/0846.htm
- Max Müller (1894) e J. Archibald Douglas (depoimento de 3 de junho de 1895) sobre Notovitch: https://tertullian.org/rpearse/scanned/notovitch.htm

## Roteiro completo
"""

out = [HEAD.format(n=len(script.B), w=sum(len(re.findall(r"[\w']+", x["t"])) for x in script.B)), "\n### Abertura\n"]
for x in script.B:
    c = x["card"]
    if c and c[0] == "chapter":
        out.append(f"\n### {c[1]} · {c[2].capitalize()}\n")
    ref = ""
    if c and c[0] == "verse":
        ref = f"  _({c[2].title().replace(' Of ', ' of ').replace(' With ', ' with ').replace(' The ', ' the ')})_"
    elif c and c[0] == "ref":
        ref = f"  _({c[1].title().replace(' C. ', ' c. ')})_"
    elif c and c[0] == "title":
        ref = f"  **[título na tela: {c[1]} / {c[2]}]**"
    elif c and c[0] == "endscreen":
        ref = "  **[tela final: Who Is Jesus?]**"
    out.append(f"- {x['t']}{ref}")
open("ROTEIRO.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ROTEIRO.md", len(script.B))
