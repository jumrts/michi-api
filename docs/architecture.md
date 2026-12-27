# Arquitetura da API Michi

A API Michi segue uma abordagem de Clean Architecture, separando a lógica de
negócio de frameworks, infraestrutura e serviços externos. As dependências
sempre apontam para dentro: `presentation` depende de `application`, que
depende de `domain`. `infrastructure` também depende de `domain` (ao
implementar seus contratos), mas `domain` nunca depende de nada fora de si
mesmo.

```
src/
├── application/
│   └── services/
├── domain/
│   ├── entities/
│   └── contracts/
├── infrastructure/
│   └── database/
│       ├── models/
│       └── repository/
└── presentation/
    └── api/
```

## Main

O ponto de entrada da aplicação é o `main.py`. Ele é responsável por criar a
aplicação FastAPI, registrar as rotas e conectar as dependências. A lógica de
negócio nunca deve ser implementada diretamente no `main.py`.

## Domain

A camada `domain` contém a lógica de negócio central da aplicação. Ela deve
permanecer independente de frameworks, bancos de dados e serviços externos —
não pode depender de FastAPI, SQLAlchemy, PostgreSQL ou qualquer outra
tecnologia relacionada à infraestrutura.

### Entities

Entities representam os principais objetos de negócio da aplicação. Elas
guardam estado, comportamento e as regras de negócio ligadas a esse estado.
Exemplos no Michi incluem `Task`, `Goal`, `Transaction` e `StudySession`.

Uma entity pode combinar dados e comportamento. Por exemplo, `Task` possui um
método `complete()` que garante a regra de que uma tarefa não pode ser
concluída duas vezes — a regra vive na entity, não nas camadas ao redor.

### Contracts

Contracts definem as interfaces das quais a camada de application depende.
Eles descrevem *o que* uma implementação deve fornecer, não *como* — por
exemplo, `TaskRepository` declara `save()` e `get_by_id()` sem saber se os
dados ficam no PostgreSQL, na memória ou em qualquer outro lugar. É isso que
mantém o domain desacoplado de qualquer tecnologia de persistência específica.

## Application

A camada `application` contém os casos de uso do sistema: ela orquestra o
fluxo entre entities e contracts. Os services são agrupados por entity
(ex: `TaskService`, `GoalService`) em vez de um arquivo por caso de uso —
cada service recebe o contrato do seu repository pelo construtor e expõe um
método por ação (`create`, `complete`, `delete`, ...).

A camada de application é dona do *fluxo* de uma operação (buscar, validar,
persistir); as *regras de negócio* em si permanecem no domain sempre que
possível — o código de application deve ler como uma sequência de passos, não
como um lugar onde novas regras são inventadas.

## Infrastructure

A camada `infrastructure` contém as implementações técnicas das quais a
application depende — tudo o que conversa com sistemas e tecnologias externas.

### Database

A pasta `database` contém a estrutura do SQLAlchemy: o `Base` declarativo do
qual todos os models herdam, a configuração de `engine`/sessão (`get_db`) e os
próprios `models/` — as classes que mapeiam diretamente para tabelas do banco
(ex: `TaskModel`). Isso é detalhe de infraestrutura; nada aqui é importado por
`domain` ou `application`.

### Repositories

Repositories implementam os contracts definidos pelo domain. O domain declara
o comportamento necessário; a infrastructure fornece a implementação concreta
(ex: `SQLAlchemyTaskRepository`), usando internamente os models e a sessão de
`database/`. Essa separação é o que torna possível trocar a tecnologia de
persistência sem mexer na lógica de negócio central.

## Presentation

A camada `presentation` expõe a aplicação para o mundo externo. As únicas
responsabilidades de uma rota são: receber a requisição, chamar o service de
application apropriado e devolver a resposta — nenhuma regra de negócio ou SQL
pertence a esta camada.

## Benefícios

Esta arquitetura proporciona:

- separação clara de responsabilidades
- menor acoplamento entre a lógica de negócio e os frameworks
- testes unitários mais fáceis
- substituição mais fácil de componentes de infraestrutura
- melhor manutenibilidade conforme o projeto cresce
- uma base de código mais organizada e escalável