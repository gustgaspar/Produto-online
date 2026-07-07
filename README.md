# Produto Online — Estratégia de Levantamento de Capital

Plano completo para levantar capital vendendo um **produto digital (infoproduto)** com investimento inicial próximo de zero, validação antes da criação e caixa rápido via Pix.

## A estratégia em uma frase

> Vender um **guia prático + pack de templates de IA aplicada** para um nicho específico, com ticket de entrada baixo (R$ 37), validado por **pré-venda** com tráfego 100% orgânico, recebendo via Pix em D+2 — e só produzir o conteúdo completo depois que a demanda estiver comprovada.

## Por que produto digital (e não físico/dropshipping)?

| Critério | Produto digital | Produto físico / dropshipping |
|---|---|---|
| Investimento inicial | ~R$ 0 (só tempo) | Estoque, frete, anúncios |
| Margem | 80–95% | 30–50% |
| Escala | Ilimitada (vende o mesmo arquivo N vezes) | Limitada por logística |
| Velocidade de caixa | Pix D+2 (Kiwify) | Ciclo de estoque + repasse |
| Risco | Baixo (valida antes de criar) | Alto (capital travado em estoque) |

## ✅ Status: produto pronto

O produto foi criado para o nicho **corretores de imóveis** e está completo em [`produto/`](produto/), com PDFs finais em [`dist/`](dist/). A Fase de produção (Semanas 5–6 do plano) já está concluída — a pré-venda pode entregar acesso imediato.

## Estrutura do repositório

| Pasta/Arquivo | Conteúdo |
|---|---|
| [`dist/`](dist/) | **PDFs finais para subir na Kiwify**: guia (15 págs.), pack de 50 prompts (12 págs.) e isca gratuita (4 págs.) |
| [`produto/guia-ia-na-pratica-corretores.md`](produto/guia-ia-na-pratica-corretores.md) | O produto principal: guia de 8 capítulos (fonte editável) |
| [`produto/prompts-50-corretores.md`](produto/prompts-50-corretores.md) | Pack de 50 prompts organizados em 6 categorias |
| [`produto/templates/`](produto/templates/) | 5 templates editáveis (descrição, follow-up 7 dias, calendário 30 dias, qualificação, controle de leads) |
| [`produto/isca-10-prompts-gratis.md`](produto/isca-10-prompts-gratis.md) | Lead magnet para construir a lista |
| [`marketing/copy-lancamento-whatsapp.md`](marketing/copy-lancamento-whatsapp.md) | Sequência de 5 mensagens da pré-venda, pronta |
| [`marketing/roteiros-reels.md`](marketing/roteiros-reels.md) | 7 roteiros de Reels para a semana de lançamento |
| [`landing/index.html`](landing/index.html) | Landing page de vendas pronta para publicar (HTML puro, sem dependências) |
| [`build/build_pdf.py`](build/build_pdf.py) | Regenera os PDFs após editar os `.md` (`python3 build/build_pdf.py`) |
| [`docs/01-pesquisa-de-mercado.md`](docs/01-pesquisa-de-mercado.md) | Dados de mercado 2026, nichos em alta, comparativo de plataformas |
| [`docs/02-estrategia.md`](docs/02-estrategia.md) | Produto escolhido, funil de vendas, precificação e canais |
| [`docs/03-plano-90-dias.md`](docs/03-plano-90-dias.md) | Execução semana a semana, da validação à escala |
| [`docs/04-projecoes-financeiras.md`](docs/04-projecoes-financeiras.md) | Cenários conservador, realista e otimista |

## Checklist de lançamento (o que falta é operacional)

1. **Criar conta na Kiwify** (gratuita) e cadastrar o produto a R$ 27 (fundador) com order bump de R$ 19.
2. **Subir os PDFs** de `dist/` + os templates de `produto/templates/` como arquivos do produto.
3. **Publicar a landing** (`landing/index.html`) no GitHub Pages/Netlify e trocar os 2 links `SUBSTITUA_LINK` pelo checkout da Kiwify.
4. **Criar o perfil** no Instagram/TikTok e gravar os 7 Reels de [`marketing/roteiros-reels.md`](marketing/roteiros-reels.md).
5. **Distribuir a isca** (`dist/isca-10-prompts-gratis.pdf`) para montar a lista de WhatsApp e disparar a sequência de [`marketing/copy-lancamento-whatsapp.md`](marketing/copy-lancamento-whatsapp.md).

## Como usar a landing page

A página em `landing/index.html` é autocontida (HTML + CSS inline, zero dependências). Para publicar gratuitamente:

1. **GitHub Pages**: Settings → Pages → aponte para a pasta `landing/` (ou copie para a raiz).
2. **Netlify / Vercel**: arraste a pasta `landing/` no painel — publicado em segundos.
3. Troque o link do botão de CTA pelo seu checkout da Kiwify (ou link de grupo de WhatsApp na fase de validação).

## Primeiro passo (hoje)

Com o produto pronto, o caminho encurtou: execute os itens 1 a 3 do checklist acima (conta na Kiwify + upload dos PDFs + landing no ar) — dá para fazer em uma tarde, custo R$ 0. Depois siga o [plano de 90 dias](docs/03-plano-90-dias.md) a partir da construção de audiência (Semana 2), usando os Reels e a copy já prontos em [`marketing/`](marketing/).
