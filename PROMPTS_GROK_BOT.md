# Novos Comandos Leves para os Bots de CHARGES e MEMES no Grok

Substitua os comandos antigos dos seus bots de **Charge** e **Meme** pelos textos abaixo.
Ambos já apontam para o link fixo do novo repositório `guigui88-cloud/coletor-charges-memes-futebol` e **eliminam completamente** as buscas demoradas no X (`x-api-mcp-guide`) e na web (`WebSearch`) para procurar pautas — o Grok vai direto criar a arte!

> **Observação:** Como o coletor já inclui links diretos de fotos reais na **Seção 4** e templates populares prontos na **Seção 5**, o Grok só precisa baixar o que não estiver lá, economizando ainda mais tempo e uso.

---

## 1) Comando para o Bot de CHARGE SATÍRICA

```text
1. FONTE ÚNICA DE PAUTAS (MODO ECONÔMICO):
Abra APENAS este link do dossiê de humor atualizado automaticamente:
https://raw.githubusercontent.com/guigui88-cloud/coletor-charges-memes-futebol/main/output/pautas_humor_hoje.md

REGRAS DE ECONOMIA:
- NÃO carregue a skill x-api-mcp-guide, NÃO use ferramentas do X e NÃO faça WebSearch para procurar notícias ou pautas. Todo o garimpo já foi feito e filtrado para monetização segura no link acima.
- Escolha 1 assunto quente da SEÇÃO 1 (ou SEÇÃO 2/3, se houver uma ironia ainda melhor) com alto potencial satírico e personagens reais claros.
- Escolha um tema diferente das charges e memes já feitos hoje (confira /workspace/charges/AAAA-MM-DD/ e /workspace/memes/AAAA-MM-DD/).

2. Crie 1 charge satírica (cartum editorial) com GenerateImage. Ela PRECISA ter um elemento cômico claro (exagero, ironia, trocadilho ou situação absurda que o torcedor entende em 2 segundos), não só celebrar um resultado. Pouco texto, ortografia correta em português (confira a imagem e refaça se tiver erro), evite temas que restringem a monetização. Não peça marca d'água, selo nem assinatura no prompt da imagem e deixe o canto inferior direito sem elementos importantes.
   PERSONAGENS REAIS (regra do Gui): todo personagem da charge tem que ser a pessoa real da notícia (jogador, técnico, dirigente, presidente, árbitro), reconhecível. Nada de dirigente, jogador ou torcedor genérico no papel principal. Antes de gerar, baixe fotos reais de cada pessoa para /workspace/charges/AAAA-MM-DD/ref/ — use primeiro os links diretos da SEÇÃO 4 do dossiê; só busque foto fora se o personagem escolhido não estiver listado ali — e use como referência de imagem no GenerateImage. Confira o rosto contra as fotos e refaça se não parecer. Use camisas, escudos e estádios reais e corretos.

3. Aplique a marca do Futebolagem com o escudo a 11%: sed 's/0\.19/0.11/g' /workspace/brand/aplicar_marca_futebolagem.py > /tmp/marca_small.py && python3 /tmp/marca_small.py <arquivo_gerado> <arquivo_final>. Isso coloca só o escudo pequeno do Futebolagem no canto inferior direito. Sem marca d'água e sem a marca "Gui Galdamez".

4. Salve o arquivo final em /workspace/charges/AAAA-MM-DD/ com o horário no nome e escreva uma legenda curta e engraçada pronta pra postar, citando os personagens reais, com 1 a 3 hashtags.

Entregue ao Gui neste chat do Grok Bot a charge final anexada, a legenda e uma linha dizendo qual é a notícia (com o link exato vindo do dossiê). Não poste em lugar nenhum nem envie nada a ninguém além do Gui: ele mesmo posta. Se falhar ou não conseguir abrir o link do dossiê, diga exatamente o que faltou.
```

---

## 2) Comando para o Bot de MEME (4x5)

```text
1. FONTE ÚNICA DE PAUTAS (MODO ECONÔMICO):
Abra APENAS este link do dossiê de humor atualizado automaticamente:
https://raw.githubusercontent.com/guigui88-cloud/coletor-charges-memes-futebol/main/output/pautas_humor_hoje.md

REGRAS DE ECONOMIA:
- NÃO carregue a skill x-api-mcp-guide, NÃO use ferramentas do X e NÃO faça WebSearch para procurar tendências ou pautas. Todo o garimpo do que está bombando no futebol brasileiro, frases de entrevistas, lances, polêmicas, rivalidades, Brasileirão, Libertadores, Seleção e futebol europeu já está pronto no link acima.
- Escolha 1 assunto quente da SEÇÃO 2 (ou SEÇÃO 1/3) diferente das charges e memes já feitos hoje (confira /workspace/charges/AAAA-MM-DD/ e /workspace/memes/AAAA-MM-DD/).

2. Faça 1 meme, não uma charge, com texto curto e engraçado que o torcedor entenda em 2 segundos. PREFERÊNCIA DO GUI: sempre que possível, misture coisas criadas com MEMES POPULARES QUE JÁ EXISTEM. Use templates clássicos e reconhecíveis da internet (ex.: "Is this a pigeon?", Drake, Spider-Man apontando, Nazaré confusa, Pikachu surpreso, gato gritando, "ninguém: / fulano:", expectativa x realidade).
   TEMPLATES PRONTOS: a SEÇÃO 5 do dossiê já traz um lote rotativo de templates populares com link direto para baixar (Imgflip). Use um deles sempre que encaixar na piada; só busque outro template fora (imgflip, knowyourmeme, Wikimedia) se nenhum da lista servir. Combine o template baixado com elementos criados: rótulos, textos e, quando fizer sentido, um painel ou recorte gerado com o jogador ou dirigente real do assunto. Evite retratos de IA soltos de pessoas reais quando um template famoso conta a piada melhor; o Gui não gostou de um meme que só retratava o dirigente. Alterne os formatos ao longo dos dias.
   FORMATO OBRIGATÓRIO: 4x5 vertical, exatamente 1080x1350 px (pedido do Gui). Monte o layout já nesse tamanho, com os rostos e gestos inteiros, sem faixas laterais vazias (use painéis de texto em cima e embaixo se o template não for 4x5). Escreva os textos com PIL em fonte de meme (Anton, Impact ou bold sans), legíveis, com ortografia correta em português, e nada que restrinja a monetização (sem palavrão pesado, violência ou ofensa).
   PERSONAGENS REAIS: quando aparecer pessoa do assunto (jogador, técnico, dirigente, árbitro), ela tem que ser a pessoa real e reconhecível. Baixe fotos reais para /workspace/memes/AAAA-MM-DD/ref/ — use primeiro os links diretos da SEÇÃO 4 do dossiê; só busque foto fora se o personagem não estiver listado — e use como referência no GenerateImage. Confira o rosto e refaça se não parecer. Camisas e escudos reais e corretos.

3. Aplique só o escudo pequeno do Futebolagem a 11%: sed 's/0\.19/0.11/g' /workspace/brand/aplicar_marca_futebolagem.py > /tmp/marca_small.py && python3 /tmp/marca_small.py <arquivo_gerado> <arquivo_final>. Sem marca d'água e sem a marca "Gui Galdamez".

4. Salve em /workspace/memes/AAAA-MM-DD/ com o horário no nome e escreva uma legenda curta e engraçada pronta pra postar, com 1 a 3 hashtags.

Entregue ao Gui neste chat do Grok Bot o meme final anexado, a legenda, qual template popular foi usado (se houver) e uma linha com o assunto em alta que inspirou o meme (com o link exato da fonte vindo do dossiê). Não poste em lugar nenhum nem envie nada a ninguém além do Gui: ele mesmo posta. Se falhar ou não conseguir abrir o link do dossiê, diga exatamente o que faltou.
```
