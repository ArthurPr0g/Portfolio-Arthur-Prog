# Backlog — ideias para depois

Ideias anotadas para não esquecer. Nada aqui está em andamento.

## Atender clientes dos EUA

### Reunião com tradução de voz automática
Página de reunião em que eu falo em português e o cliente ouve em inglês, e ele
fala em inglês e eu ouço em português. Motivo: meu inglês ainda não é bom o
suficiente para conversas.
- Antes de construir: pesquisar se Google Meet, Zoom ou Teams já oferecem
  tradução de voz em tempo real, e quanto custa.
- Anotado em 17/10/2026.

### Contratar um intérprete
Alternativa à tradução automática para reuniões importantes (fechamento,
apresentação de proposta).
- Anotado em 17/10/2026.

### Agenda para clientes marcarem reunião (era a "ideia esquecida")
Calendário no portfólio mostrando meus horários livres das 2 contas Google (pessoal + LM),
para o cliente agendar sozinho. Escolhido: **Cal.com** (grátis, conecta as 2 contas Google
e checa conflitos antes de mostrar os horários).
- Falta o Arthur: criar a conta no Cal.com, conectar as 2 agendas e criar "Conversa de 20 min".
- Depois: seção de agendamento no portfólio (PT-BR, PT-PT, EN) + botão no contato.
- Lembrado em 19/10/2026.

## Serviço: e-mail profissional sem mensalidade do Google
Oferecer aos clientes da Prog `contato@dominiodocliente` com caixa de entrada, agenda e página de
agendamento, sem pagar Google Workspace (R$ 34,50 a R$ 39,20 por usuário/mês no anual, conferido
em 16/11/2026). Base: **Mailflare** (github.com/hieunc229/mailflare, AGPL-3.0), na Cloudflare,
recebendo grátis pelo Email Routing e enviando pelo Resend (3.000 e-mails/mês grátis).
- Limites conferidos no código (16/11/2026): o plano grátis tem **um usuário só** (o administrador,
  com quantas caixas e domínios quiser); login para outra pessoa, encaminhamento e caixa
  compartilhada exigem licença Pro ou Team (preço não publicado). Uma instalação por conta da
  Cloudflare, e o domínio precisa estar com o DNS nessa conta.
- Logo, para cliente: uma instalação na conta da Cloudflare do próprio cliente, com ele como
  administrador. Cobrar a implantação (DNS, caixas, importação do Gmail) e, se quiser, suporte mensal.
- Teste em andamento: Prog Imports, Prog Soluções e VitaliTI (de graça, como piloto). Ver se o
  e-mail chega bem (spam), se o envio não cai e quanto suporte dá antes de vender.
- Anotado em 16/11/2026, a partir de um Reel do Igor Henrique (15/11/2026).

## Vídeos e criativos para anúncios
Gerar vídeos e peças para anúncios (Instagram, Meta Ads, LinkedIn etc.) com
qualidade de estúdio: motion design, edição tipo Photoshop/Illustrator e 3D no
Blender quando fizer sentido. Objetivo: resultado "surreal de ótimo".
- Ao começar: definir para qual oferta (portfólio, Prog Imports, planos EUA/Europa),
  formato (Reels/Stories/feed) e roteiro; usar as skills de motion/áudio/arte do
  repo da Prog Imports como referência de padrão.
- Lembrar das vozes de IA permitidas (VoxCPM2, ver memória do Claude).
- Anotado em 19/10/2026.

## Portfólio: plano para deixar profissional (análise de 19/10/2026)
Feito em 19/10/2026: 3 projetos repetidos removidos; projetos, números e depoimentos
logo depois do topo; menu reordenado; ícones no lugar dos emojis em "O que construo";
números por case (fatos publicados, exemplos só com ?rascunho=1); depoimentos ligados
ao case; lugares prontos para foto, e-mail e agenda; versão de Portugal (/pt-pt).
Fotos feitas (19/10): Arthur sentado em cima da janela de projetos no topo da página (novo topo com frase de valor e clientes) e avatar no contato; tênis refeitos com máscara manual.
Falta: domínio + e-mail, link de agenda, números reais, fotos/links dos depoimentos,
emojis da página de planos, vídeos.

Fase 1 — rápido e de alto impacto:
- Domínio próprio + e-mail profissional (o endereço .vercel.app é o maior sinal de amador).
- Foto real, nome completo e cidade na seção "Quem sou" (precisa do Arthur).
- Cortar projetos repetidos: "Sites Institucionais", "E-commerce" e "Sistema Financeiro"
  reaproveitam telas de outros cases; ficar com 5–6 cases fortes.
- Depoimentos com foto ou logo, cargo, link (LinkedIn/site) e um resultado concreto.
- Botão "Agendar conversa de 20 min" (Cal.com/Calendly) e e-mail, além do WhatsApp
  — essencial para clientes dos EUA e da Europa.
- Trocar os emojis usados como ícones por ícones/ilustrações próprios.
Fase 2 — depende de dados do Arthur:
- Reescrever os cases com números (antes/depois, tempo economizado, vendas,
  acessos), papel do Arthur, prazo e desafios.
- Topo do site mostrando trabalho (mockups dos projetos), não só o nome.
- Mockups em aparelhos e vídeos curtos de cada sistema funcionando (liga com o item de vídeos).
- Logos dos clientes numa faixa "Clientes".
- Reordenar: trabalho → serviços/preços → depoimentos → sobre → contato; enxugar
  Método (10 etapas), IA e Competências.
Fase 3:
- Medir visitas (Vercel Web Analytics).
- Política de privacidade (exigida para clientes da Europa).
- Números da seção "Números" só com o que der para provar.

## Pendências da conversa de 17/10/2026
- ~~Portfólio: confirmar como vou receber dos EUA~~ → **Asaas** (decidido 19/10/2026): cartão
  estrangeiro, cobrado em reais ao câmbio do dia (sem link de pagamento, sem parcelar, sem Pix/boleto).
  Páginas EN e PT-PT ajustadas. Falta: pedir na Asaas a liberação de clientes estrangeiros
  (análise de até 4 dias úteis; cadastrar o cliente antes). Se um dia quiser cobrar em dólar:
  comparar Stripe, PayPal, Wise e Payoneer.
- **Portfólio:** cadastrar o site no Google Search Console e mandar o código da
  "Tag HTML" para colocar no site e enviar o sitemap.
- **Portfólio:** avaliar domínio próprio (ex.: arthurprog.com). Trocar `SITE` em
  `app/src/rotas.js`.
- **Prog Imports:** aba Desempenho dos notebooks sem teste idêntico, usando o
  modelo testado mais parecido com aviso (desempenho um pouco abaixo / acima /
  próximo). As referências já foram pesquisadas.
- **Todos os sistemas:** revisão de segurança completa (começar pela Prog Imports
  e pelo Bem Fast).
