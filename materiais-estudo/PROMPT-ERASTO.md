# Prompt de continuidade (para colar no Claude Code)

Abra o Claude Code na pasta do projeto `leiprova` e cole:

---

Vou dar continuidade à frente de estudos e desenvolvimento de materiais da OAB do projeto leiprova.

1. Atualize o repositório e traga a pasta de materiais:
   - `git fetch origin`
   - Se a branch `materiais-estudo-oab` ainda não tiver sido mesclada na `main`, faça
     `git checkout materiais-estudo-oab`. Se já tiver sido mesclada, faça `git checkout main && git pull`.
2. Leia `materiais-estudo/README.md` inteiro. Ele explica:
   - os 7 guias já prontos, em `materiais-estudo/guias/`;
   - como funcionam os geradores, em `materiais-estudo/geradores/`;
   - o padrão editorial aprovado;
   - os cuidados obrigatórios.
   Leia também o `AGENTS.md` do projeto.
3. Confirme que consegue gerar um PDF:
   - instale `reportlab` e `pypdfium2`;
   - configure `GUIAS_FONT_DIR` se não estiver no Windows;
   - rode `python build.py teste.pdf` em `materiais-estudo/geradores/etica_profissional`;
   - me diga se faltou alguma fonte.
4. Abra 2 ou 3 PDFs da pasta `guias/` para entender o visual e o tom. O guia mais recente e completo
   é o nº 07, de Ética Profissional.
5. Depois, me pergunte qual será o próximo guia. Para cada guia novo:
   - siga exatamente o mesmo padrão: capa, capítulos, caixas, conceito para fechar, flashcards e
     revisão de véspera;
   - confira leis e julgados em fontes oficiais, respeitando a regra do edital (nada que entre em
     vigor depois de 21/09/2026 é cobrado no 48º Exame);
   - revise visualmente com `qa.py`;
   - salve o PDF em `materiais-estudo/guias/` e o gerador em `materiais-estudo/geradores/<materia>/`;
   - faça commit numa branch própria.

Fale comigo em português.

---
