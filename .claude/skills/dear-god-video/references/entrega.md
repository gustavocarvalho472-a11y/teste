# Entrega

## Conferir
`dg P confere en|pt` já roda dentro de `tudo`. Aceite quando:
- duração, 1920×1080 (ou 1080×1920) e −14 LUFS, com pico abaixo de −0,5;
- transcrição acima de 95% igual ao roteiro, com diferenças só em números, nomes e sussurros;
- nenhum silêncio ou tela preta que você não planejou;
- folha de quadros sem os defeitos da lista em `visual.md`;
- no Short, emenda OK e a frase da volta faz sentido.

Diga ao usuário o que foi conferido e o que não dá para conferir daqui: você não ouve o vídeo. Peça que ele ouça a versão em português antes de postar.

## Capa
`P/capa.py` gera 1280×720. Um rosto, 2 ou 3 palavras enormes que **não repetem o título**, contraste forte, curiosidade ("THEIR WIVES", "WHERE IS EVE?", "THEY RETURNED"). Faça 2 ou 3 de verdade diferentes para o teste A/B do YouTube, reduza a 160 px e veja se ainda se lê. No canto inferior direito vai o relógio do YouTube: deixe livre.

## Textos, cada um no seu bloco
- **Título:** pergunta com o nome procurado ("What Happened to…"), até 65 caracteres, mais 2 reservas.
- **Descrição:** `✝️ A Christian message.` + 2 frases que vendem a pergunta sem dar a resposta · o que é Bíblia e o que não é · a pergunta do comentário · `CHAPTERS` (saída de `dg P capitulos en`, começando em 0:00) · `READ IT YOURSELF` com os versículos · observação sobre o cânon, se usar Enoque · `CREDITS` (Met e Cleveland, Open Access CC0; Pexels; música e som originais; voz de IA) · 3 hashtags.
- **Tags**, separadas por vírgula. **Comentário fixado** com a escolha A ou B.
- **Short:** título com `#shorts`, descrição curta, comentário que manda para o vídeo longo.
- **Na hora de postar:** não é para crianças; Educação; idioma inglês; subir o `.srt`; tela final nos últimos 12 s com o vídeo na moldura da esquerda; vídeo relacionado no Short; marcar **conteúdo alterado ou sintético** se o Studio perguntar e a regra do momento pedir.

Modelo pronto: `exemplo/A1/KIT.md` e `exemplo/A1/SHORT.md`.

## Mandar
SendUserFile, na ordem: longo em inglês · longo em português · Shorts · capas e `.srt`. Uma legenda curta em cada arquivo dizendo "POSTAR" ou "CONFERIR". Mande cada vídeo assim que passar na conferência, sem esperar o resto. A mensagem final é curta: o que postar, em que ordem, e os blocos para copiar.
