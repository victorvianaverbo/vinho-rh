# Especificação de Layout: Palco Vinho com RH

## Identidade Visual Base
- **Paleta de Cores:**
  - Fundo Principal (Light): `#FBF8F5`
  - Cards / Elementos em Destaque: `#FFFFFF`
  - Vinho Principal: `#7D1104`
  - Vinho Escuro: `#44211F`
  - Vinho Mais Escuro (Sombras/Gradientes): `#700119`
  - Dourado Principal: `#FDC633`
  - Dourado Escuro: `#AD7400`
  - Texto Principal (Escuro): `#1A1110`
  - Texto Mutado: `#595959`
- **Tipografia:**
  - Headings: `Cinzel Decorative` (Pesos: 400, 700, 900)
  - Body: `Poppins` (Pesos: 300, 400, 600, 700)
  - *Veredito:* Serif Clássico / Romano + Sans-serif Geométrico (Editorial Premium).

---

## Seção 1: Hero

### Arquétipo e Constraints
- **Arquétipo:** Foco Dominante e Tipografia (Sem imagem de fundo)
- **Constraints:** Padding Simétrico e Amplo (Single Focus), Headline >150px (em percepção de impacto), Hover Lift (no botão).
- **Justificativa:** Como optamos por uma abordagem sem fotos no hero, a atenção total deve ir para a copy impecável e a força da tipografia serifada, criando um impacto de "manifesto" premium.

### Conteúdo
- **Label:** Chamada Oficial
- **Headline:** Seja Protagonista no **Palco do Vinho** com RH
- **Parágrafo:** O Vinho com RH não é apenas um evento. É um ecossistema de alta influência onde as mentes mais brilhantes da gestão de pessoas se encontram para debater o futuro do mercado. Se você tem uma trajetória sólida, cases reais e um conteúdo que merece ser compartilhado com os principais tomadores de decisão do país, esta é a sua oportunidade de subir no nosso palco – seja como palestrante principal ou membro de um painel de discussão.
- **CTA:** Quero Ser Palestrante ou Painelista

### Layout
- **Estrutura:** `flex` column, centralizado vertical e horizontalmente.
- **Posicionamento:** `min-height: 80vh`, `padding: 8rem 5% 5rem`. O text-container terá `max-width: 900px` e `margin: 0 auto`.

### Tipografia
- **Label:** Poppins, 0.875rem, uppercase, letter-spacing 4px, font-weight 600.
- **Headline:** Cinzel Decorative, clamp(3rem, 6vw, 5rem), font-weight 700, line-height 1.15.
- **Parágrafo:** Poppins, 1.15rem, font-weight 400, line-height 1.6.

### Cores
- **Fundo:** `#FBF8F5`
- **Label:** `#7D1104` com linhas adjacentes.
- **Headline:** `#44211F` (Destaque em gradiente Dourado `#FDC633` to `#D49A11`).
- **Parágrafo:** `#595959`
- **Botão:** Linear gradient `#FDC633` to `#AD7400`, Texto `#111`.

### Elementos Visuais
- Linhas finas (1px, largura de 2rem) ladeando o Label Superior na cor `#7D1104`.
- Botão primário sem bordas, com cantos arredondados suaves (4px).

### Animações
- Revelação progressiva dos elementos (Text Reveal). Fade Up suave sequencial: Label (0ms), Title (150ms), Descrição (300ms), Botão (450ms). Duração 800ms `cubic-bezier(0.165, 0.84, 0.44, 1)`. 

### Interatividade
- **Hover no CTA:** `translateY(-4px)` e `box-shadow: 0 15px 30px rgba(253, 198, 51, 0.4)`.

### Responsividade
- **Mobile (<768px):** Font-size no limite inferior do clamp (3rem), gap menor, botão assume `width: 100%`.

---

## Seção 2: Benefícios ("Por que palestrar no Vinho com RH?")

### Arquétipo e Constraints
- **Arquétipo:** Bento Box (Tipográfico / Data Dense Variante)
- **Constraints:** Off-Grid Element (números gigantes de fundo), Hover Glow, Asymmetric Dividers (tamanhos diferentes de boxes).
- **Justificativa:** Refoge da tradicional "três colunas com ícones". Usa tipografia de numerais enorme como elemento gráfico principal em grids assimétricos para passar ar de curadoria restrita.

### Conteúdo
- **Label:** Oportunidade
- **Título:** Por que palestrar no **Vinho com RH?**
- **Parágrafo (Intro):** Participar como palestrante ou painelista não é apenas uma exposição. É um selo de autoridade exclusivo.
- **Card 1:** Networking de Elite - Conecte-se diretamente com gestores, diretores e CEOs que estão moldando o futuro do RH no Brasil em ambientes desenhados para conexões reais.
- **Card 2:** Selo de Autoridade - Consolide sua marca pessoal como uma referência técnica e estratégica no setor através de uma curadoria premium.
- **Card 3:** Alto Impacto - Compartilhe suas ideias em um formato que privilegia a troca profunda, o debate inteligente e, claro, uma excelente curadoria de vinhos entre líderes.

### Layout
- **Estrutura Container:** `padding: 5rem 10% 120px`. Grid CSS customizado.
- **Grid Setup (Desktop):** 3 colunas iguais. 2 Linhas de `350px`. 
  - Card 1 (Large): grid-column: 1 / 3, grid-row: 1 / 2.
  - Card 2 (Tall): grid-column: 3 / 4, grid-row: 1 / 3.
  - Card 3 (Wide): grid-column: 1 / -1, flex-direction: row horizontal interligando a parte inferior. (No design atual, ele sobrepõe, ajustaremos para empilhar se necessário, mas o padrão Bento Box com 3 colunas e Wide ocupando "1 a -1" foi o aprovado). 

### Tipografia
- **Títulos dos Cards:** Cinzel Decorative, 1.35rem (1.5rem no menor, 1.75rem no Wide), Bold.
- **Corpo:** Poppins, 0.95rem (1.05rem nos menores, 1.1rem no Wide).
- **Numerais "Ícones":** Cinzel Decorative, 3rem (5rem no Wide), Peso 900.

### Cores
- **Fundo Seção:** `#FBF8F5` com `radial-gradient` sutil de Dourado translúcido na borda superior direita.
- **Cards (1 e 2):** Fundo `#FFFFFF`, Borda `rgba(0,0,0,0.05)`, Título `#44211F`, Texto `#595959`, Numeral `#7D1104` (Opacity 0.15).
- **Card 3 (Wide):** Fundo Gradiente (`#44211F` to `#700119`), Título `#FDC633`, Texto `rgba(255,255,255,0.85)`, Numeral `#FDC633` (Opacity 0.3).

### Animações
- Bento Box Cards entram com Scroll Timeline (Fade Up Staggered): 0ms, 150ms, 300ms, na entrada à view.

### Interatividade
- **Hover Reveal/Lift nos Cards:** `translateY(-5px)`, border-color mudando para Vinho Transparente, Shadow ampliado. O Bento Wide brilha com box-shadow dourado sutil.

### Responsividade
- **Tablet (<1024px):** Grid colapsa para 2 colunas.
- **Mobile (<768px):** Grid colapsa para 1 coluna total. O wide card passa de `flex-direction: row` para `column` com align-items: flex-start.

---

## Seção 3: O que buscamos

### Arquétipo e Constraints
- **Arquétipo:** Rule of Thirds / Split Reveal (Vertical com lista fixada na esquerda e scroll interativo na direita - se aplicável, ou alternativamente, um layout focado em Tipografia Mista.)
- **Constraints:** Off-Grid Element, Sticky Element (Coluna esquerda fica fixa enquanto a direita rola os tópicos de interesse), Mix Font Weights.
- **Justificativa:** Usar o padrão "Sticky Sidebar" para dar ênfase à triagem de alto nível.

### Conteúdo
- **Título:** O que buscamos em nossos palestrantes?
- **Conteúdo (Coluna Esquerda):** Não buscamos apenas "palestras motivacionais". Buscamos técnica, método e resultados comprovados. Estamos selecionando profissionais que dominam temas cruciais.
- **Tópicos (Coluna Direita - Cards Flutuantes/Itens de Lista Grandes):**
  1. Estratégia de Negócios e RH
  2. Cultura e Liderança de Alta Performance
  3. Tecnologia e Inovação em Gestão de Pessoas
  4. Futuro do Trabalho e Experiência do Colaborador

### Layout
- **Estrutura Container:** `padding: 120px 5%`, `display: flex`, `gap: 5rem`, `background-color: #0f0a0a` (Fundo Escuro cria contraste dramático - "Dark Mode Toggle").
- **Coluna Esquerda (35%):** Texto de intro, `position: sticky; top: 120px`.
- **Coluna Direita (65%):** Lista flexível verticamente, com espaçamento amplo `gap: 3rem`.

### Tipografia
- **Título Esq:** Cinzel Decorative, 2.5rem, `#FDC633` (Dourado).
- **Texto Esq:** Poppins, 1.1rem, `rgba(255,255,255,0.7)`.
- **Itens Dir:** Poppins (Alternando pesos: Numeral 300, Texto 600), tamanho 2rem, cor `#FFFFFF`.

### Cores
- Fundo totalmente escuro (`#0f0a0a`), quebrando o padrão claro do Hero e Bento Box para dar efeito "Wow/Dark Mode".
- Hover nos tópicos da direita ilumina a cor em `transition` ou gera um underline animado (Hover Underline) dourado.

### Animações
- Revelação Fade Left dos tópicos à medida que ocorrem no viewport (Scroll Progress).

### Interatividade
- **Hover Itens Dir:** O título ganha cor `#FDC633` e ocorre um sutil slide-right (`transform: translateX(10px)`).

### Responsividade
- **Mobile (<1024px):** Sticky Element desativado (`position: relative`). Colunas empilham (`flex-direction: column`). Tópicos da direita diminuem para `1.5rem`.

---

## Seção 4: Processo de Seleção

### Arquétipo e Constraints
- **Arquétipo:** Scroll Cinematico / Timeline
- **Constraints:** Curved Section (Separação curva no topo), Scroll Progress (Linha vertical acompanhando o scroll), Numbered List / Type as Image.
- **Justificativa:** Etapas de um processo imploram visualmente por um formato cronológico (Timeline).

### Conteúdo
- **Título:** Como funciona o processo de seleção?
- **Conteúdo (Pequeno sub-título):** Para manter o nível de excelência do evento, todas as participações no palco passam por uma curadoria rigorosa.
- **Passos:**
  1. **Aplicação:** Você preenche o formulário detalhando sua experiência e o tema que deseja abordar.
  2. **Curadoria:** Nossa equipe analisa seu perfil, seu histórico e a relevância do seu conteúdo para a próxima edição.
  3. **Entrevista:** Os perfis pré-selecionados passam por uma conversa de alinhamento para garantir que a entrega esteja no padrão Vinho com RH.

### Layout
- **Estrutura:** Background claro novamente (`#FBF8F5`). Título centralizado. Embaixo, contêiner de `max-width: 800px` em formato `relative`. Uma linha de `2px` vertical descendo à esquerda (ou pelo centro) conectando os 3 blocos de conteúdo.

### Tipografia
- **Título:** Cinzel Decorative, 2.5rem.
- **Títulos das Etapas:** Poppins Bold, 1.5rem.
- **Corpo:** Poppins Regular, 1rem.

### Cores
- **Linha do Tempo:** Background `#D9D9D9` que "preenche" de `#7D1104` via scroll.
- **Bolas da Timeline:** Fundo `#FFFFFF`, Borda `2px solid #7D1104`, bolinha interna (ativa) `#FDC633`.

### Animações
- Fill dinâmico da linha principal conectado com Scroll Progression Javascript/CSS nativo.
- As etapas sofrem Fade in e Scale In ao passar pela posição visual (Intersection Observer).

### Interatividade
- Foco apenas visual, sem clique necessário (além do avanço natural da leitura do fluxo).

### Responsividade
- **Mobile (<768px):** A linha se oculta ou encosta colada no eixo de margem esquerda, com os textos alinhados à direita dela.

---

## Seção 5: Fechamento / Formulário 

### Arquétipo e Constraints
- **Arquétipo:** Isolated Element / Single Focus Form.
- **Constraints:** Background Escurecido (Depth Blur da cor vinho para criar seriedade no aviso de vagas limitadas), Mixed Fonts na Headline Final, Magnetic Button.
- **Justificativa:** Última chance de ação; o formulário Typeform (ou custom) terá integração nativa com o aviso.

### Conteúdo
- **Aviso:** Atenção: As vagas para palestrantes e painelistas são extremamente limitadas por edição. O preenchimento deste formulário não garante a participação, mas inicia o seu processo de curadoria oficial.
- **Formulário:** (Renderização via iframe ou script de formulário de terceiro / nativo).
- **Sub-título/CTA visual acima do form:** "Preencha a aplicação abaixo e inicie o processo"

### Layout
- Cobre o centro da tela. Altura mínima de `80vh`. Fundo Radial Vinho-Escuro.
- O Formulário estará em um card branco (Glassmorphism sutil `backdrop-filter: blur`, cor `rgba(255,255,255,0.05)`) suspenso com bordas finas Douradas translúcidas para dar aspecto finalizador "VIP".

### Tipografia
- **Aviso:** Poppins Italics, 1rem, text-align center, max-width 600px.
- **Título Final:** Cinzel Decorative 3rem.

### Cores
- Fundo: Radial Gradient `circle at center` (`#44211F` para `#0f0a0a`).
- Texto Fundo: `#FFFFFF` e Dourado nos Títulos.

### Interatividade e Micro-interações
- Botões de Submit do próprio formulário devem refletir o design da página (se for botão customizado). Hover com glow.

### Responsividade
- Card do formulário englobando `width: 95%` em telas menores. Padings frontais reduzidos de `5rem` para `3rem`.

---

## Detalhes de Craft Adicionais
- **Scroll Suave Geral:** Navegação com `scroll-behavior: smooth` ao longo de toda a estrutura HTML.
- **Seleção de Texto Customizada:** O usuário ao destacar um texto verá cor de fundo `#7D1104` e cor do texto `#FFFFFF` no `::selection`.
- **Noise Sutil (Opcional TBD):** Poderemos adicionar uma layer de `.png` muito fina (`opacity: 0.03`) em background `pointer-events: none` para reforçar uma vibe tangível de "papel ou material rústico editorial".
