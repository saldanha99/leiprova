# Estudos e desenvolvimento de materiais

Frente nova do projeto (nome técnico `leiprova`, marca **Edital Lei Seca**): guias de estudo próprios
para a 1ª fase da OAB. Hoje é estudo pessoal; no futuro, deve virar uma linha de materiais próprios
da plataforma.

Esta pasta **não entra no build nem na imagem Docker** da aplicação (veja `.dockerignore`).

## O que já existe

| Nº | Guia | PDF | Gerador |
|----|------|-----|---------|
| 01 | Poderes Administrativos | `guias/01 - Poderes Administrativos.pdf` | (não versionado; primeira versão, layout simples) |
| 02 | Processo Legislativo, edição ampliada (89 p.) | `guias/02 - ...` | `geradores/processo_legislativo_ampliado/` |
| 03 | Poder Legislativo, edição ampliada (85 p.) | `guias/03 - ...` | `geradores/poder_legislativo_ampliado/` (rodar `apply.py`, que gera `build.py`) |
| 04 | Direito do Trabalho (97 p.) | `guias/04 - ...` | `geradores/direito_do_trabalho/` |
| 05 | Processo do Trabalho (78 p.) | `guias/05 - ...` | `geradores/processo_do_trabalho/` |
| 06 | Direitos Fundamentais (89 p.) | `guias/06 - ...` | `geradores/direitos_fundamentais/` |
| 07 | Ética Profissional (113 p.) | `guias/07 - ...` | `geradores/etica_profissional/` |
| 08 | Recursos no Processo Penal (79 p.) | `guias/08 - ...` | `geradores/recursos_processo_penal/` |
| 09 | Juizados Especiais Criminais (63 p.) | `guias/09 - ...` | `geradores/juizados_especiais_criminais/` |
| 10 | Direito do Consumidor (70 p.) | `guias/10 - ...` | `geradores/direito_consumidor/` |

`geradores/lib.py`, `art.py`, `build.py` e `build_poder_legislativo.py` na raiz são o modelo original
(nºs 02 e 03 na primeira edição).

## Como gerar um PDF

Requisitos: Python 3, `reportlab` e `pypdfium2` (este só para a revisão visual), e as fontes
Georgia, Bodoni MT (`BOD_R/B/I.TTF`) e Segoe UI. As fontes **não** estão no repositório, por licença.
No Windows elas já existem em `C:/Windows/Fonts`. Em outro sistema, aponte a pasta:

```bash
pip install reportlab pypdfium2
export GUIAS_FONT_DIR="/caminho/das/fontes"   # opcional no Windows
cd materiais-estudo/geradores/etica_profissional
python build.py saida.pdf
python qa.py saida.pdf 1 16 folha.png          # folha de contato das páginas 1 a 16
```

## Como cada guia é montado

- `build.py` executa, em ordem, os arquivos de capítulo (`e0_intro.py` … `e9_rev.py`, por exemplo).
  Um capítulo só entra se o arquivo existir. O último capítulo precisa chamar `card_backs()`; sem ele
  o build falha com "undefined destination fcb1".
- `lib.py`: layout e componentes, como `opener`, `H1/H2/H3`, `P`, `B`, `N`, `callout(kind, items, title)`,
  `table`, `ill`, `steps`, `flashcards`, `card_backs`.
- `art.py` e `art_<matéria>.py`: capa, ícones e ilustrações. A capa de cada guia é definida por
  `art.COVER.update({...})` e por uma função `cover()` própria.
- As caixas (`callout`) usam os tipos abaixo:

  | Tipo | Caixa |
  |------|-------|
  | `key` | ideia-chave |
  | `ex` | exemplo |
  | `fgv` | como a FGV cobra |
  | `corr` | correção |
  | `upd` | atualização |
  | `mem` | para fixar |
  | `low` | baixa incidência |
  | `ana` | para entender · quem é quem |
  | `caso` | caso prático |
  | `stf` | o STF já decidiu |
  | `cor` | correntes |
  | `fim` | conceito para fechar; use `conceito(texto)` |

- Para criar um guia novo, copie a pasta do guia mais recente e troque a capa, os ícones, a lista de
  capítulos em `build.py` e o conteúdo.

## O padrão editorial (aprovado pelo proprietário)

- Foco na 1ª fase da OAB (FGV, 48º Exame, prova em 10/01/2027).
- Pela regra do edital (item 3.6.14.4), não se cobra legislação que entre em vigor depois da publicação
  do edital (21/09/2026). Ensine a regra vigente na data do edital e sinalize a mudança posterior numa
  caixa `upd`.
- Estilo objetivo: conceito, explicação e foco nos temas que mais caem, com etiquetas de incidência
  (altíssima, alta, média, baixa). O que é de baixa incidência vai em explicação curta, avisada.
- Cada tema segue esta ordem:
  1. ideia simples;
  2. analogia do cotidiano ("quem é quem");
  3. regra técnica com o artigo;
  4. caso prático fictício;
  5. julgado narrado (STF, STJ ou TST);
  6. pegadinha da FGV;
  7. **conceito para fechar**.
- Cada capítulo termina com flashcards (carta de baralho com verso clicável). O último capítulo é
  sempre uma revisão de véspera: pontos que mais caem, números e conceitos.
- Na abertura de cada guia, confira o peso da matéria na prova e o mapa de estudo do usuário. O peso deve
  vir de uma **contagem real das 10 últimas provas** (lendo as questões, por exemplo no acervo do JurisWay),
  dizendo quais Exames entraram. Não apresente estimativa como se fosse levantamento. O nº 08 tem o modelo.
- Revise com folhas de contato (`qa.py`). As armadilhas conhecidas são:
  - cabeçalhos de tabela e grade sobrepostos: alargar a coluna ou encurtar o texto;
  - títulos longos em `flow_fn` e `steps`: usar títulos curtos.

## Cuidados

- Conteúdo jurídico exige fonte oficial: Planalto, STF, STJ, TST. Confira as leis recentes antes de
  escrever. Na Ética, por exemplo, entram a Lei 14.365/2022, a Lei 14.612/2023 e a Lei 15.472/2026.
- Não copie material de cursos de terceiros, como PDFs de cursinho, para dentro desta pasta. Eles
  servem só como referência do que estudar. Os guias são texto próprio.
- Para virar produto da plataforma, estes guias precisam passar pelos gates editoriais do projeto
  (`AGENTS.md`). Não abra canais comerciais nem flags sem decisão do proprietário.

## Próximos passos sugeridos

- Outras matérias de alta incidência: Direito Administrativo (refazer o nº 01 no padrão novo),
  Processo Civil, Penal, Processo Penal, Civil, Empresarial, Tributário e Constitucional (organização
  do Estado e controle de constitucionalidade).
- Banco de questões próprias por guia, no mesmo padrão FGV, sem reutilizar questões de terceiros.
