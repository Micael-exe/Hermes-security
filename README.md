<div align="center">
 
# Argent
 
**Skills de segurança da informação para agentes de IA, desenvolvidas e executadas com o Hermes Agent.**
 
![Hermes Agent](https://img.shields.io/badge/Harness-Hermes%20Agent-1f6feb?style=for-the-badge)
![Foco](https://img.shields.io/badge/Foco-Ciberseguran%C3%A7a-b60205?style=for-the-badge)
![Abordagem](https://img.shields.io/badge/Abordagem-Defensiva-2ea043?style=for-the-badge)
 
![Skills](https://img.shields.io/badge/Formato-SKILL.md-555555?style=flat-square)
![AGENTS.md](https://img.shields.io/badge/Padr%C3%A3o-AGENTS.md-555555?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(BR)-555555?style=flat-square)
 
[Visão geral](#visão-geral) · [Hermes](#utilização-do-hermes) · [Skills](#skills-de-segurança) · [Conhecimento](#base-de-conhecimento) · [Instalação](#instalação-e-uso) · [Estrutura](#estrutura-do-projeto)
 
</div>
 
---
 
## Visão geral
 
O **Argent** reúne as skills de segurança da informação criadas para um agente de IA mentor. O objetivo é ensinar estudantes a analisar vulnerabilidades com uma abordagem **defensiva e didática**, mostrando como profissionais de segurança raciocinam, e não apenas apontando falhas ou entregando comandos.
 
O projeto foi desenvolvido e executado com o **Hermes Agent**, e segue o formato aberto de skills (`SKILL.md`) e o padrão `AGENTS.md`.
 
| Componente | Descrição |
|------------|-----------|
| Skill `vulnerability-analysis` | Processo guiado de análise defensiva de vulnerabilidades |
| Base `security-basics.md` | Fundamentos de segurança consultados pelo agente |
| Exemplo `app.py` | Implementação de autenticação segura em Python |
 
---
 
## Utilização do Hermes
 
O [Hermes Agent](https://hermes-agent.nousresearch.com/docs), da Nous Research, foi o harness utilizado em todo o desenvolvimento do projeto. O harness é o programa em que o agente é executado: ele lê as instruções do projeto, carrega as skills e conduz a conversa com o estudante.
 
### Papel do Hermes neste projeto
 
| Etapa | Como o Hermes foi utilizado |
|-------|-----------------------------|
| Desenvolvimento | Criação e refinamento da skill de segurança e da base de conhecimento |
| Execução | Leitura do `AGENTS.md` e aplicação da skill conforme a necessidade do estudante |
| Testes | Validação do fluxo de análise com cenários de estudo e laboratório |
 
### Compatibilidade
 
Como o projeto usa o padrão `AGENTS.md` e skills no formato `SKILL.md`, ele não depende exclusivamente do Hermes. Outros harnesses compatíveis também podem executá-lo:
 
| Harness | Documentação |
|---------|--------------|
| **Hermes** (utilizado) | https://hermes-agent.nousresearch.com/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
 
---
 
## Skills de segurança
 
### vulnerability-analysis
 
Skill de [Análise de Vulnerabilidades](dio-agent/skills/vulnerability-analysis/SKILL.md). Ajuda o estudante a compreender vulnerabilidades de segurança da informação com foco em defesa.
 
**Indicada quando o estudante:**
 
- menciona vulnerabilidades ou CVEs;
- fala sobre falhas de segurança;
- deseja avaliar um servidor ou entender riscos;
- solicita melhorias de segurança;
- quer aprender análise defensiva.
 
#### Fluxo de análise
 
| Etapa | Descrição |
|-------|-----------|
| 1. Entender o cenário | Identifica o sistema, a tecnologia, se o ambiente é de estudo ou produção e o comportamento observado. Na falta de informação, não assume. |
| 2. Explicar o conceito | Apresenta o que é a vulnerabilidade, por que ocorre e qual princípio de segurança afeta. |
| 3. Analisar o risco | Identifica a falha, descreve impacto e probabilidade e classifica a severidade (Baixa, Média, Alta ou Crítica), justificando. |
| 4. Mostrar a investigação | Explica o objetivo de cada verificação (versões, configurações, logs, serviços expostos, boas práticas) antes de apresentar qualquer comando. |
| 5. Recomendar melhorias | Propõe medidas defensivas e explica o motivo de cada uma. |
| 6. Verificar o aprendizado | Pergunta se o estudante deseja aprofundar o conceito ou analisar outro cenário. |
 
#### Formato das respostas
 
Cada análise é organizada em seis seções: **resumo, conceito, impacto, investigação, correção e aprendizado**.
 
#### Regras de conduta
 
| O agente nunca | O agente sempre |
|----------------|-----------------|
| Incentiva ataques contra sistemas reais | Explica segurança defensiva |
| Fornece instruções para invasão de sistemas | Explica o raciocínio por trás de cada passo |
| Trata uma hipótese como certeza | Incentiva o uso de ambientes de laboratório |
| | Desenvolve o pensamento crítico do estudante |
 
#### Exemplo de uso
 
```
Quero analisar uma vulnerabilidade.
- Sistema: [ex: servidor web do meu laboratório]
- Ambiente: [estudo ou produção]
- Tecnologia: [ex: Apache 2.4, Python/Flask, MySQL]
- O que observei: [ex: porta aberta, erro nos logs, versão antiga]
```
 
---
 
## Base de conhecimento
 
O arquivo [`security-basics.md`](dio-agent/agent/knowledge/security-basics.md) reúne os fundamentos consultados pelo agente:
 
| Conceito | Definição |
|----------|-----------|
| Vulnerabilidade | Falha em sistema, aplicação ou processo que pode permitir comportamento indesejado |
| Ameaça | Elemento capaz de explorar uma vulnerabilidade |
| Risco | Combinação entre probabilidade e impacto |
| Princípios | Confidencialidade, integridade e disponibilidade |
 
**Boas práticas:** manter sistemas atualizados, usar autenticação forte, aplicar o princípio do menor privilégio, monitorar eventos, realizar backups e corrigir vulnerabilidades conhecidas.
 
---
 
## Exemplo prático: autenticação segura
 
O arquivo [`app.py`](dio-agent/agent/app.py) demonstra um login em Python que aplica as boas práticas ensinadas pela skill:
 
| Prática | Objetivo |
|---------|----------|
| Hash PBKDF2-HMAC-SHA256 com salt aleatório e 600.000 iterações | Nunca armazenar a senha em texto puro |
| Formato de hash versionado | Facilitar a atualização do algoritmo no futuro |
| Consulta SQL parametrizada | Prevenir SQL Injection |
| Comparação em tempo constante (`hmac.compare_digest`) | Evitar ataques de temporização |
| Validação de entradas com falha fechada | Negar acesso a hashes malformados, senhas muito longas ou iterações fora do intervalo aceito |
 
---
 
## Instalação e uso
 
**1. Instale o Hermes.** Siga a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
 
**2. Clone o repositório.**
 
```bash
git clone <URL-DO-SEU-REPOSITORIO>
```
 
**3. Abra a pasta `dio-agent` no Hermes.** Ela contém o arquivo `AGENTS.md`, que define o agente.
 
**4. Registre a skill no `AGENTS.md`.** O agente só aplica uma skill listada na tabela **Skills** do `AGENTS.md`. Adicione a linha abaixo, e a referência à base de conhecimento na seção correspondente:
 
```markdown
| Análise de vulnerabilidades | quer analisar vulnerabilidades, entender riscos de segurança ou aprender proteção defensiva | `skills/vulnerability-analysis/SKILL.md` |
```
 
```markdown
- `agent/knowledge/security-basics.md`: fundamentos de segurança da informação (vulnerabilidade, ameaça, risco, princípios e boas práticas).
```
 
**5. Converse com o agente** usando o modelo de prompt da seção [Exemplo de uso](#exemplo-de-uso).
 
> **Aviso:** utilize o Argent apenas em ambientes de estudo e laboratório, ou em sistemas para os quais você possua autorização.
 
---
 
## Estrutura do projeto
 
```
ArgentAI/
└── dio-agent/
    ├── AGENTS.md                           Definição do agente (lida pelo Hermes)
    ├── agent/
    │   ├── app.py                          Exemplo de autenticação segura
    │   └── knowledge/
    │       └── security-basics.md          Fundamentos de segurança da informação
    └── skills/
        └── vulnerability-analysis/
            ├── SKILL.md                    Processo da skill
            └── README.md                   Resumo da skill
```
 
---
 
## Criando novas skills de segurança
 
1. Crie uma pasta em `skills/` com nome curto em inglês (por exemplo, `log-analysis`).
2. Adicione um `SKILL.md` com o cabeçalho (`name` e `description`) e o processo passo a passo.
3. Registre a skill na tabela **Skills** do `AGENTS.md`.
 
---
 
## Créditos
 
- **Skills de segurança, base de conhecimento e exemplo de autenticação:** Micael Marcos ([@Micael-exe](https://github.com/Micael-exe)).
- **Harness:** [Hermes Agent](https://hermes-agent.nousresearch.com/docs), da Nous Research.
 
---
 
<div align="center">
 
Aprender segurança é entender como proteger, e não como atacar.
 
</div>
 