---
name: dear-god-video
description: Produz os vídeos do canal bíblico em inglês "Dear God" (@DEARGOD1212) no padrão aprovado do vídeo das esposas dos anjos caídos - documentário bíblico com tipografia cinética, estátuas e gravuras de museu, texturas, narração e trilha original - e o Short em laço, sempre com uma versão em inglês para postar e uma em português para conferir, mais capa, legenda e textos prontos. Use SEMPRE que o usuário pedir "próximo vídeo", "faz o A2 / B4", "vídeo dos gigantes, de Eva, de Maria Madalena, de Moisés, de Caim, do Livro de Enoque", "nesse nível / nessa qualidade", "Short desse vídeo", "pro Dear God", roteiro, capa, título ou descrição desse canal, mesmo sem citar a skill. É diferente da video-ilustracao, que é desenho chapado sobre dores do dia a dia.
---

# Dear God: vídeo bíblico no padrão A1

O motor inteiro está nesta pasta: animação, voz, som, render e conferência. O vídeo A1, *What Happened to the Wives of the Fallen Angels?*, foi aprovado com "ficou muito incrível" e está completo em `exemplo/A1/`. Ele é a régua: na dúvida sobre como resolver uma cena, veja como o A1 resolveu.

`<skill>` = esta pasta. `P` = pasta do vídeo, por exemplo `dear-god/B4-giants` no repositório. Toda etapa roda por `bash <skill>/dg P ETAPA …` (sem argumentos, ele lista as etapas).

Fale com o usuário em português do Brasil, curto e direto. O vídeo é em inglês; a versão em português existe para ele conferir.

## O que entregar, sempre
1. Vídeo longo em inglês, para postar.
2. O mesmo vídeo em português, para conferir.
3. Short nas duas línguas, com final fechado e chamada para se inscrever.
4. Capa (2 ou 3 versões para teste A/B) e legenda `.srt` em inglês.
5. Título, descrição, tags e comentário fixado, **cada um no seu bloco de código**.

Os vídeos vão **no chat**, com SendUserFile: ele compartilha dali direto no YouTube. O chat recusou 531 e 480 MiB (o limite informado mudou de 500 para 400), então o `junta` para em 370.

## Caminho

### 0. Preparar
`bash <skill>/setup.sh` em toda sessão nova (o container é descartável). Depois `bash <skill>/dg P novo`, que cria a pasta com um modelo que já funciona, `short/` incluído.

### 1. Tema, tese e embalagem
Leia `references/canal.md` (fila de vídeos, títulos, o que já saiu). Defina **antes do roteiro**: a pergunta do título, a capa em 2 ou 3 palavras e a tese emocional em uma frase. No A1: *"todo mundo fala dos anjos; ninguém perguntou das mulheres; a história pode esquecer um nome, Deus não"*. Sem tese, o vídeo vira lista de curiosidades.

Confira os fatos nas fontes antes de escrever: texto bíblico (KJV, domínio público), 1 Enoque, Josefo, comentaristas. Guarde referência e versículo exatos. O público corrige erro nos comentários, e a honestidade sobre o que é Bíblia e o que é tradição é parte da marca.

### 2. Roteiro
Leia `references/roteiro.md` e escreva `P/roteiro.py` nas duas línguas, em frases que correm como conversa: ele já recusou um roteiro por estar "travado", cheio de frase curta. **Mostre o roteiro ao usuário antes de produzir**, porque mudar frase depois custa voz, alinhamento e render. Se ele já disse "pode fazer, dê o seu melhor", mostre e siga sem esperar.

### 3. Arte
Leia `references/visual.md`. Procure obras com `dg P arte busca conferir/obras.png "consulta" …`, olhe a folha, preencha `P/obras.py` e rode `dg P arte prepara`. Há 50 obras testadas no acervo.

### 4. Voz
Leia `references/som-voz.md`. Português: `dg P kokoro pt` (grátis). Inglês: `dg P cartesia`, voz Romeo, paga por caractere (`dg P cartesia custo` diz quanto). Sem crédito, `dg P kokoro en`, voz Michael, grátis e aprovada no B4. Outra opção é a vidIQ, voz Brian, usada no A1: `dg P falas` calcula o custo e, **com 20 créditos ou mais, diga o total e espere o sim.** Depois `dg P alinhar en` e `dg P alinhar pt`.

### 5. Cenas
Escreva `P/cenas.py`, uma função por linha do roteiro, com os tempos vindos da voz. Trabalhe em blocos de 8 a 12 cenas e confira cada bloco **nas duas línguas**:
`dg P cenas en conferir/en.png 0 1 2 …` e `dg P cenas pt conferir/pt.png 0 1 2 …`, e abra as folhas com Read (estão em `P/conferir/`). O português é mais comprido e é onde o texto estoura.

### 6. Som
Escreva `P/som.py` lendo o roteiro ao lado: impacto na palavra-chave, música que muda de acorde quando a história vira.

### 7. Render e conferência
Antes, `dg P checa en` e `dg P checa pt`: em segundos ele acha deixa que não existe na narração, o erro que derruba o render no meio.

`dg P tudo en` e `dg P tudo pt` **em segundo plano**. Ele faz som, imagem, montagem, legenda e conferência. Dez minutos de vídeo levam perto de 30 min por língua em 4 núcleos, então rode uma língua de cada vez e use a espera para o Short, a capa e os textos. Se mudar só o desenho de uma cena depois, `dg P tudo en 34 35` refaz os pedaços das cenas 34 e 35 e aproveita o resto.

Leia a saída de `confere` inteira e olhe a folha de quadros. Você não ouve nem assiste; isso é o que substitui os olhos e os ouvidos.

### 8. Short, capa e textos
`references/short.md` e `references/entrega.md`.

### 9. Guardar
Commit no branch de trabalho: roteiro, cenas, som, obras, `voz/*/words.json`, textos. **Não suba vídeo, `cache/`, `seg/` nem `out/`**: o repositório `teste` é público e o vídeo ainda não saiu. Atualize `references/canal.md` com o que foi produzido e as lições novas.

## O que não negociar
Cada item veio de um pedido ou de um erro real.
- **Texto que vive com a voz.** Palavra nasce fina, cresce e engrossa ao ser dita. Texto parado na tela foi o que ele rejeitou primeiro.
- **Nada de cinza chapado.** Fundo é textura com grão, cor quente, luz e sombra. Paleta em `visual.md`.
- **Fonte Gotham**, se houver arquivo dela em `P/font/`; senão Montserrat, que é a alternativa livre mais próxima. A Gotham é paga: não baixe de site pirata.
- **Som sem Content ID.** Tudo é sintetizado aqui. Nada de música de banco, nem trecho de filme.
- **Fonte na tela.** Selo dourado = Bíblia, vermelho = Enoque, azul = história, vinho = tradição. O que é imaginação, a narração diz que é.
- **Roteiro próprio.** Aprender a estrutura de um canal é bom; repetir as frases dele põe a monetização em risco.
- **Cada vídeo puxa o próximo.** A última fala abre a pergunta do vídeo seguinte.
