# Guia Rápido: Colocar a Fonte de Charges & Memes no Piloto Automático (Grátis no GitHub)

Igual fizemos com o `coletor-pautas-futebol`, este coletor roda sozinho no GitHub **6 vezes por dia** (**07:00, 10:00, 13:00, 16:00, 19:00 e 22:00 — horário de Brasília**), mesmo com o seu Mac desligado, para manter o Grok sempre abastecido com o que está bombando no futebol agora.

---

## Passo 1 — Criar o repositório no GitHub (1 minuto)
1. Acesse https://github.com/new (logado na sua conta `guigui88-cloud`).
2. Nome do repositório: `coletor-charges-memes-futebol`
3. Deixe como **Public** e clique em **Create repository**.
4. Clique em **uploading an existing file** e arraste **todos os arquivos desta pasta** (incluindo a pasta oculta `.github/workflows/update_humor_dossier.yml` — no Finder do Mac, aperte `Cmd + Shift + .` para enxergar a pasta `.github`).
5. Clique em **Commit changes**.

### Seu link fixo da fonte de Charges & Memes será:
```text
https://raw.githubusercontent.com/guigui88-cloud/coletor-charges-memes-futebol/main/output/pautas_humor_hoje.md
```

---

## Passo 2 — Ativar e testar o robô automático
1. No repositório no GitHub, clique na aba **Actions**.
2. Se aparecer um botão verde para habilitar workflows, clique nele.
3. No menu da esquerda, clique em **Atualizar Fonte de Charges e Memes**.
4. Clique em **Run workflow** → **Run workflow** (botão verde).
5. Aguarde ~15 a 30 segundos até ficar com o check verde (`✅`).
6. Abra o link fixo acima no navegador — você já verá o arquivo atualizado com pautas de Charge, pautas de Meme, placares quentes, fotos de referência da Wikipedia e templates prontos do Imgflip!

---

## Passo 3 — Atualizar os dois comandos no Grok Bot
1. Abra o arquivo `PROMPTS_GROK_BOT.md` desta pasta.
2. Copie o **Comando 1 (Charge Satírica)** para o seu bot/agendamento de Charges.
3. Copie o **Comando 2 (Meme 4x5)** para o seu bot/agendamento de Memes.
4. Pronto! Agora o Grok não perde mais tempo nem cota pesquisando X/web — ele abre 1 único link e já parte direto para criar a arte.
