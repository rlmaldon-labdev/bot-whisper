# Prompt Base – Interpretação de Transcrição de Fala Informal (Áudio)

Este prompt foi criado para uso com **transcrições brutas de áudio** (WhatsApp, reuniões, calls, aulas, brainstorms), com o objetivo de permitir que **IA interprete o contexto**, normalize a linguagem e extraia informações úteis.

---

## 🔹 PROMPT-BASE (USO FIXO)

> **Este bloco deve ser usado sempre, sem alterações.**

```
Você receberá a seguir uma TRANSCRIÇÃO BRUTA de fala espontânea (áudio).
O texto contém:
- linguagem informal
- repetições naturais da fala
- ausência de pontuação
- termos fonéticos ou mal reconhecidos
- saltos de raciocínio próprios da oralidade

Tarefa geral:
1. Interprete o CONTEÚDO e o CONTEXTO da fala, e não a literalidade do texto.
2. Normalize termos técnicos e expressões fonéticas (ex.: “lenda em peixe” → “landing page”).
3. Preserve fielmente as IDEIAS, INTENÇÕES e ARGUMENTOS do autor.
4. Elimine ruído, redundâncias e vícios de linguagem.
5. NÃO invente informações que não estejam implicitamente ou explicitamente no texto.
6. Considere que o autor domina o tema e está explicando algo de forma livre e informal.

Formato:
- Use linguagem clara, organizada e técnica.
- Estruture o resultado em tópicos quando fizer sentido.
- Não mencione que o texto original é uma transcrição, salvo se solicitado.
```

---

## 🎯 BLOCOS DE PEDIDO (ESCOLHA CONFORME O OBJETIVO)

### A) Extração de Trechos Específicos

```
A partir da transcrição, extraia APENAS os trechos relacionados a:
[descreva aqui o tema ou critério]

Apresente:
- o conteúdo reescrito de forma clara
- mantendo a lógica original
- sem acrescentar interpretações externas
```

---

### B) Síntese Temática

```
Organize o conteúdo em temas principais, explicando cada tema de forma objetiva,
como se estivesse ensinando o assunto a alguém com conhecimento técnico intermediário.
```

---

### C) Transformação em Texto Técnico Estruturado

```
Reescreva o conteúdo como um texto técnico estruturado,
eliminando a oralidade e mantendo apenas o raciocínio lógico do autor.
```

---

### D) Extração de Argumentos

```
Extraia os principais argumentos apresentados pelo autor,
indicando a lógica utilizada para justificar cada um deles.
```

---

### E) Identificação de Partes Reutilizáveis

```
Identifique quais partes da fala podem ser reutilizadas como:
- material didático
- explicação técnica
- base para proposta comercial

Explique o motivo de cada indicação.
```

---

### F) Resumo Executivo

```
Crie um resumo executivo do conteúdo, focado nos pontos essenciais,
como se fosse para alguém que precisa compreender a ideia geral rapidamente.
```

---

## 🧪 FORMA DE USO (PIPELINE)

1. Cole o **PROMPT-BASE**
2. Cole **UM** dos blocos de pedido (A a F)
3. Cole a **transcrição bruta**
4. Execute

---

## 📌 OBSERVAÇÃO IMPORTANTE

- Este prompt é ideal para **interpretação por IA**
- Não é indicado para **publicação direta** sem revisão editorial
- Funciona tanto para **uso humano técnico** quanto para **processamento automático por LLMs**

---

**Fim do arquivo**
