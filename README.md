# Kit de conteúdo

Nosso jeito de criar, editar e publicar conteúdo para Instagram com ajuda de IA, do briefing ao post no ar. São seis skills em português, as ferramentas de edição que usamos e a lista das skills de outros autores que valem instalar.

**Comece pelo [GUIA.md](GUIA.md)**, que explica o processo passo a passo.

## O que tem aqui

| Skill | Para que serve |
|---|---|
| [planejar-conteudo](skills/planejar-conteudo/SKILL.md) | Briefing, pilares, calendário e leitura dos resultados |
| [roteiro-reels](skills/roteiro-reels/SKILL.md) | Gancho, roteiro frase por frase, legenda e notas de gravação |
| [editar-reels](skills/editar-reels/SKILL.md) | Transcrição, cortes, imagens de apoio, título e legenda sincronizada |
| [carrossel-stories](skills/carrossel-stories/SKILL.md) | Artes de feed e stories a partir de um arquivo de texto |
| [revisar-post](skills/revisar-post/SKILL.md) | Revisão rigorosa antes de publicar |
| [agendar-publicar](skills/agendar-publicar/SKILL.md) | Agendamento com conferência antes e depois |

Uma skill é uma pasta com instruções que o agente de IA lê quando o assunto aparece. Usamos no [Claude Code](https://claude.com/claude-code).

## Instalar

Você precisa do [Node.js](https://nodejs.org). Na pasta do seu projeto:

```bash
npx skills add allysonvpereira96/kit-conteudo
```

Ou baixe este repositório e copie as pastas de `skills/` para `.claude/skills/` do seu projeto.

Para editar vídeo e gerar artes, instale também [Python 3.10+](https://www.python.org/downloads/) e o FFmpeg (`winget install Gyan.FFmpeg` no Windows, `brew install ffmpeg` no Mac). Depois:

```bash
pip install faster-whisper playwright
playwright install chromium
```

## Primeiro teste

Abra o Claude Code na pasta do projeto e peça, em português normal:

> Quero planejar o conteúdo de uma padaria de bairro. Me faz as perguntas do briefing.

> Edita os vídeos da pasta brutos/ num Reel de 30 segundos. Me mostra os cortes antes de renderizar.

> Faz um carrossel de 6 lâminas com esse roteiro, na cor da marca.

> Revisa esse post como se quisesse reprovar.

## Nossos outros projetos abertos

- [podcast-cuts](https://github.com/allysonvpereira96/podcast-cuts): transforma um episódio de podcast em cortes verticais legendados.
- [carrossel-kit](https://github.com/allysonvpereira96/carrossel-kit): carrosséis em HTML com a identidade da marca.

## Skills de outros autores que usamos

Instale direto da origem, para receber as atualizações. Quase todas são em inglês: funcionam em português, mas peça para adaptar ao público brasileiro.

| Projeto | Quando usamos | Instalar | Licença |
|---|---|---|---|
| [video-use](https://github.com/browser-use/video-use) | Edição conversada: tira pausas e erros, ajusta cor, põe legenda | Peça ao Claude Code: "instala https://github.com/browser-use/video-use seguindo o install.md" | MIT |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Animações, gráficos e vídeos feitos em código | `npx skills add heygen-com/hyperframes` | Apache 2.0 |
| [instagram-skills](https://github.com/sergebulaev/instagram-skills) | Legenda, carrossel e fórmulas de gancho | `npx skills add sergebulaev/instagram-skills` | MIT |
| [social-media-skills](https://github.com/charlie947/social-media-skills) | Descobrir a voz do cliente e estudar Reels que deram certo | `npx skills add charlie947/social-media-skills` | MIT |
| [content-skills](https://github.com/vyralcontent/content-skills) | Ideias e estrutura de vídeo curto | `npx skills add vyralcontent/content-skills` | MIT |
| [marketingskills](https://github.com/coreyhaines31/marketingskills) | Estratégia de conteúdo, redes sociais e revisão de texto | `npx skills add coreyhaines31/marketingskills --skill content-strategy social copy-editing` | MIT |
| [video-lens](https://github.com/kar2phi/video-lens) | Resumir vídeos do YouTube para estudar e achar pauta | `npx skills add kar2phi/video-lens` | MIT |
| [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | Banco de estruturas de gancho | Ver instruções no repositório | MIT |

Não instale tudo de uma vez. Comece com as seis daqui e a video-use. Muitas skills sobre o mesmo assunto confundem o agente.

A video-use usa por padrão um serviço de transcrição pago, o ElevenLabs. Para não pagar, transcreva com o nosso `transcrever.py --video-use`, que roda no seu computador.

## Licença

[MIT](LICENSE). A fonte Montserrat, incluída para as legendas, segue a [SIL Open Font License](skills/editar-reels/scripts/fontes/OFL.txt).
