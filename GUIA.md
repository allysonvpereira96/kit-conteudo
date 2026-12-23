# Como a gente cria conteúdo, passo a passo

Este é o processo que usamos em perfis de negócios locais e em perfis próprios. A IA faz boa parte do trabalho braçal. As decisões, a aprovação e a cara do conteúdo continuam com pessoas.

```
entender → planejar → APROVAR → roteirizar → gravar → editar → revisar → APROVAR → agendar → medir
   ↑                                                                                         │
   └──────────────────────────── o que aprendemos volta para o começo ───────────────────────┘
```

As duas aprovações evitam a maior parte do retrabalho: uma na pauta, antes de escrever, e outra no material final, antes de postar.

## 1. Entenda o negócio de verdade

Abra uma pasta para o cliente e preencha o brief: o que vende, para quem, em que região, quem trabalha lá, o que os clientes perguntam no balcão. Anote também o que ele deixou de fazer.

Já erramos por deduzir o tipo de negócio pelo nome da empresa. Os roteiros saíram bem escritos e inúteis. Hoje o que não foi confirmado fica entre [colchetes] até alguém responder.

Anote o número de seguidores do primeiro dia. Sem isso não dá para mostrar evolução.

**Skill:** `planejar-conteudo` · **Peça:** "Me faz as perguntas do briefing desse cliente."

## 2. Veja o que já funcionou

Antes de ter ideias, olhe os últimos 20 a 30 posts do perfil. Num negócio local que atendemos, os vídeos com o dono falando para a câmera tinham passado de 5 mil e de 13 mil visualizações. As artes prontas de fornecedor ficavam entre 150 e 500. A pauta mudou ali mesmo: gente de verdade na frente, arte de fornecedor nos stories.

Depois olhe de 5 a 10 perfis do mesmo nicho. Procure posts que foram muito melhor que o normal **daquele perfil**. Copie a lógica, nunca o texto ou a arte.

## 3. Monte o calendário

Um ponto de partida para negócio local:

| Formato | Frequência | Serve para |
|---|---|---|
| Reels | 3 a 4 por semana | Alcançar gente nova |
| Carrossel | 1 por semana | Ser salvo e compartilhado |
| Stories | 1 por dia | Manter contato com quem já segue |

Nos Reels, varie: quem faz, uma explicação útil, um caso real ou produto, e humor ou trend.

Para os stories, crie uma grade fixa. Assim a equipe sabe o que mandar:

| Dia | Story |
|---|---|
| Segunda | Caso ou cliente da semana, com autorização |
| Terça | Dica rápida falada |
| Quarta | Enquete ou pergunta |
| Quinta | Novidade ou produto |
| Sexta | Quadro fixo do perfil |
| Sábado | Horário e lembrete |

Combine um dia para a equipe mandar as fotos da semana seguinte. Sem esse combinado, a grade não se sustenta.

**Aprove a pauta com o cliente aqui.**

## 4. Escreva o roteiro

Cada vídeo tem uma ideia e uma prova: demonstração, caso, número medido ou opinião de quem entende. Se um concorrente pudesse postar igual trocando a logo, a ideia ainda está fraca.

O roteiro é uma tabela com a fala de um lado e a imagem do outro:

| # | Fala | Imagem na tela |
|---|---|---|
| 1 | "Roupa suja se lava em casa." | Duas pessoas discutindo, tom de novela |
| 2 | "Em casa? A minha eu mando buscar." | Terceira pessoa passa com a sacola, calma |
| 3 | "Buscar?" | As duas param a briga |

Escreva como a pessoa fala e leia em voz alta. Faça três ganchos diferentes e escolha um.

**Skill:** `roteiro-reels` · **Peça:** "Escreve 4 roteiros com as pautas aprovadas, frase por frase, prontos pra gravar."

## 5. Grave em lote

Uma gravação a cada 15 dias, de umas 3 horas, pode render de 8 a 10 Reels. Leve os roteiros impressos ou no celular.

- Celular em pé, luz de frente, lente limpa.
- Um take por frase. Travou, repete só aquela.
- Dois segundos parado antes e depois da fala.
- Muitas imagens de apoio: mãos, detalhe, fachada, processo. Elas salvam a edição.
- Se a pessoa disser do jeito dela e ficar melhor, fique com o jeito dela.
- Em lugar barulhento, use microfone de lapela. Áudio ruim é difícil de consertar.

## 6. Edite

A ordem importa:

1. **Transcreva.** O programa escreve cada palavra com o tempo exato, no seu computador e de graça.
2. **Escolha os cortes lendo.** É mais rápido que assistir várias vezes. Saem erros, repetições e esperas.
3. **Comece pela melhor frase.** Se ela está no meio, traga para a abertura.
4. **Cubra as emendas** com imagem de apoio ou um zoom leve.
5. **Corrija a legenda.** A transcrição erra nomes, siglas e palavras em inglês.
6. **Coloque título e legenda** na área que o Instagram não cobre.
7. **Confira** a folha de quadros e assista inteiro com som.

O plano de edição é um arquivo simples, então mudar um corte leva segundos:

```json
{
  "saida": "final.mp4",
  "trechos": [
    {"arquivo": "take1.mp4", "de": 0.7, "ate": 6.4},
    {"arquivo": "take2.mp4", "de": 2.4, "ate": 9.0, "zoom": 1.08}
  ],
  "apoio": [{"arquivo": "detalhe.mp4", "em": 3.0, "ate": 5.5}],
  "titulo": {"texto": "Como a gente faz", "ate": 3.5},
  "legenda": {"destaque": "#FFC233"},
  "correcoes": {"bite": "Byte"}
}
```

Você não precisa escrever isso à mão. O agente monta a partir da conversa.

**Skill:** `editar-reels` · **Peça:** "Edita esses takes num Reel de 30 segundos. Me mostra os cortes antes de renderizar."

Qual ferramenta usar:

| Material | Ferramenta |
|---|---|
| Takes curtos gravados no celular | `editar-reels`, deste kit |
| Edição conversada, com ajuste de cor | [video-use](https://github.com/browser-use/video-use) |
| Episódio de podcast | [podcast-cuts](https://github.com/allysonvpereira96/podcast-cuts) |
| Vídeo sem ninguém na câmera, com animação | [HyperFrames](https://github.com/heygen-com/hyperframes) |

## 7. Faça os carrosséis e stories

Texto primeiro, arte depois. Uma ideia por lâmina. A última é um resumo para salvar.

No visual, menos funciona melhor: foto real, uma cor dominante, uma fonte, texto reto. Uma leva nossa foi reprovada por ser colorida e com letra arredondada demais. Ficou infantil. A versão com foto e uma cor só passou.

Aprove a capa e uma lâmina antes de fazer o resto.

**Skill:** `carrossel-stories` · **Peça:** "Transforma esse texto num carrossel de 7 lâminas com essas fotos."

## 8. Revise tentando reprovar

Quem escreveu não enxerga os próprios erros. Abra uma conversa nova e peça uma revisão dura. Olhe principalmente:

- Telefone, horário, preço e data.
- Afirmação sem fonte.
- Frase genérica, com cara de IA.
- Regras do setor. Saúde, direito, veterinária e finanças têm normas de publicidade.

**Skill:** `revisar-post` · **Peça:** "Revisa como se quisesse reprovar."

**Aprove o material final com o cliente aqui.**

## 9. Agende e confira

Usamos o [Meta Business Suite](https://business.facebook.com), que é gratuito e agenda Instagram e Facebook. Peça ao cliente acesso de parceiro, sem trocar senha.

Agende de uma a duas semanas por vez. Depois abra o Planner e confira dia, hora, conta e ordem das lâminas. Anote tudo no calendário.

Cuidado com arte que diz "amanhã" ou "sábado": ela só serve para um dia. Vídeo que depende de música em alta sai pelo app, no celular.

**Skill:** `agendar-publicar`

## 10. Meça e aprenda

Espere 48 horas para a primeira leitura e 7 dias para comparar. Olhe envios, salvamentos e tempo assistido antes de olhar curtidas.

Escreva o que aprendeu no arquivo do cliente: o que aconteceu, com que números e o que muda. Anote também cada correção que o cliente pedir, com as palavras dele. O agente lê esse arquivo antes de começar a próxima leva, e é isso que faz o conteúdo ficar com a cara do cliente ao longo dos meses.

## Rotina da semana

| Quando | O quê |
|---|---|
| Segunda | Ler os números e ajustar a pauta |
| Terça | Roteiros e textos |
| Quarta | Edição e artes |
| Quinta | Revisão, aprovação e fotos da equipe |
| Sexta | Agendar a semana seguinte e conferir |
| A cada 15 dias | Gravação em lote |

## O que aprendemos errando

- **Vídeo parado não segura.** Num perfil sem rosto, imagem única com texto ficou bem abaixo dos vídeos em que a ideia aparece em movimento.
- **Dica que termina em propaganda perde a graça.** Feche com "salva essa dica".
- **Copiar o formato sem a força do tema não funciona.** O molde não carrega um assunto fraco.
- **Uma palavra muda o valor.** "Higienização" e "lavagem" passam impressões diferentes. Pergunte ao cliente como ele chama o próprio serviço.
- **Emenda se confere com o ouvido.** O gráfico do áudio parece certo e a fala soa cortada.
- **Texto inclinado** parece erro para muita gente. Deixe reto.
- **Música:** use a do app do Instagram ou uma com licença conferida.

## Se for começar hoje

1. Instale o kit ([README](README.md)).
2. Preencha o brief de um cliente só.
3. Analise os últimos 20 posts dele.
4. Aprove 4 pautas.
5. Grave, edite e revise.
6. Publique, espere 7 dias e anote o que aprendeu.

Só depois disso instale mais skills ou aumente a frequência.
