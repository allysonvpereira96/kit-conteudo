---
name: carrossel-stories
description: Cria carrosséis (1080x1350) e stories (1080x1920) para Instagram a partir de um arquivo de texto, com a identidade da marca. Usar quando pedirem "carrossel", "stories", "arte para o feed", "post de dica" ou "checklist para salvar".
---

# Carrossel e stories

## 1. Texto antes da arte

Carrossel de 6 a 8 lâminas:

1. **Capa:** pergunta ou promessa específica, com até 8 palavras.
2. **Meio:** uma ideia por lâmina. Título curto e uma ou duas frases.
3. **Fim:** resumo em lista para salvar, com um pedido só.

Post de dica termina em "salva pra depois". Sem telefone, endereço ou propaganda no final.

Stories: uma mensagem por tela, legível em 3 segundos. Se a arte diz "amanhã" ou "hoje", anote no calendário que ela só pode sair naquele dia.

Tema de saúde, dinheiro ou lei: busque fonte confiável, guarde o link junto da legenda e peça a conferência do responsável técnico.

## 2. Direção visual

- Foto real do negócio primeiro. Banco de imagem só quando faltar.
- Uma cor dominante, uma fonte e pouco texto. Muita cor e desenho deixam a marca infantil.
- Texto reto, com contraste, longe das bordas.
- Em imagem gerada por IA, confira mãos, placas, letras e logos. Não use para fingir equipe, cliente ou resultado que não existe.

Mostre a capa e uma lâmina do meio para aprovação antes de produzir todas.

## 3. Gerar

```bash
pip install playwright && playwright install chromium     # só na primeira vez
python scripts/gerar.py exemplo/post.json
```

Copie [exemplo/post.json](exemplo/post.json), troque a marca, as fotos e os textos. O formato completo está no começo de `scripts/gerar.py`. O programa avisa quando um texto passa da área segura: encurte o texto antes de diminuir a letra.

Abra todas as imagens em tamanho de celular antes de entregar.

Quer slides mais elaborados, em HTML livre? Use o [carrossel-kit](https://github.com/allysonvpereira96/carrossel-kit).
