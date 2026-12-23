---
name: editar-reels
description: Edita vídeo bruto em Reel vertical com corte de erros e pausas, imagens de apoio, título e legenda sincronizada, usando ferramentas grátis no próprio computador. Usar quando pedirem "edita esse vídeo", "tira os erros", "coloca legenda", "corta em Reel" ou "faz variações de gancho".
---

# Editar Reels

Saída: MP4 vertical 1080x1920 a 30 quadros, com legenda, volume ajustado e os originais intactos.

Precisa de Python 3.10+, FFmpeg no PATH e `pip install -r scripts/requirements.txt`. Os comandos abaixo partem da pasta desta skill.

## 1. Entender o material

- Copie os brutos para uma pasta de trabalho. Nunca edite o original.
- Confira duração e orientação de cada arquivo com `ffprobe` e olhe um quadro de cada take.
- Pergunte só o que mudar a edição: objetivo, trecho obrigatório, o que não pode aparecer.

## 2. Transcrever

```bash
python scripts/transcrever.py pasta/take1.mp4 pasta/take2.mp4
```

Leia o `.transcricao.txt`. A transcrição erra nomes próprios, siglas e palavras em inglês. Anote as trocas para o campo `correcoes`.

## 3. Decidir os cortes

- Comece pela frase mais forte. Se ela estiver no meio, traga de 4 a 9 segundos dela para a abertura, com o áudio real da pessoa.
- Corte tropeços, repetições e esperas longas. Mantenha a respiração natural e as frases completas.
- Nunca corte uma negação ou ressalva de um jeito que mude o sentido.
- Corte entre palavras, deixando cerca de 0,1 s antes e depois.
- Para disfarçar a emenda, use `"zoom": 1.08` no trecho seguinte ou cubra com imagem de apoio.
- Coloque a imagem de apoio no instante em que a pessoa fala daquilo.

Mostre a lista de cortes antes de renderizar quando o vídeo for longo ou o cliente for sensível.

## 4. Montar

Escreva o `plano.json` ao lado dos vídeos (o formato completo está no começo de `scripts/editar.py`) e rode:

```bash
python scripts/editar.py pasta/plano.json
```

Vídeo de iPhone em HDR é convertido sozinho. Mesmo assim confira a pele e os brancos.

Para testar ganchos diferentes na mesma cena:

```bash
python scripts/variacoes.py pasta/cena.mp4 --gancho "Frase A" --gancho "Frase B"
```

## 5. Conferir

```bash
python scripts/conferir.py pasta/final.mp4
```

Abra a folha gerada. Nenhum texto deve cair nas áreas vermelhas, cobrir a boca ou tapar o que está sendo mostrado. Depois **assista inteiro com som**, prestando atenção em cada emenda. Se você é um agente e não consegue ouvir, diga isso na entrega e peça que uma pessoa escute.

## Estilo

- Texto sempre reto, nunca inclinado.
- Legenda branca, em negrito, com até 3 palavras por vez, entre y=1290 e y=1490.
- Título entre y=250 e y=600, acima da cabeça.
- Uma cor de destaque, a da marca.
- Rosto preenchendo a tela. Evite vídeo deitado no meio com fundo borrado.
- Nada de imagem parada com texto por cima durante o vídeo todo.
- Música em alta entra pelo app do Instagram na hora de postar.

## Casos especiais

| Situação | O que fazer |
|---|---|
| Duas ou mais pessoas falando | Ajuste `centro` por trecho. Não use enquadramento automático que persegue o rosto: treme |
| Podcast com vários convidados | Entregue o trecho deitado, sem corte lateral, se alguém for enquadrar à mão |
| Episódio longo | Use o [podcast-cuts](https://github.com/allysonvpereira96/podcast-cuts) |
| Edição conversada, com ajuste de cor | Use a [video-use](https://github.com/browser-use/video-use). `transcrever.py --video-use` gera a transcrição que ela lê, sem precisar de serviço pago |
| Animação, gráfico, abertura | Use o [HyperFrames](https://github.com/heygen-com/hyperframes) |
