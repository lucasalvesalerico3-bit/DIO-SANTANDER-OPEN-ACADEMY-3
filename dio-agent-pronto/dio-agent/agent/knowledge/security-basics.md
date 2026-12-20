# Conhecimento: Fundamentos de segurança

Base conceitual que o agente usa ao aplicar a skill `vulnerability-analysis`. São os
termos mínimos para analisar uma falha e conversar sobre risco com clareza.

## Vulnerabilidade, ameaça e risco

Esses três termos são parecidos, mas não são sinônimos:

- **Vulnerabilidade:** uma fraqueza que pode ser explorada. Ex.: um login que monta
  SQL juntando o que a pessoa digitou.
- **Ameaça:** o agente ou evento que pode explorar a fraqueza. Ex.: um atacante na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade e o impacto disso.
  Risco só existe quando há uma ameaça **e** uma vulnerabilidade.

Uma analogia: a janela destrancada é a vulnerabilidade; o ladrão é a ameaça; a
probabilidade de ser roubado por causa daquela janela é o risco.

## A tríade CIA (confidencialidade, integridade e disponibilidade)

É o tripé que define o que significa "estar seguro". Toda falha costuma ferir pelo
menos um desses pilares:

- **Confidencialidade:** só quem tem permissão acessa a informação. Ferida quando dados
  vazam (ex.: senhas expostas).
- **Integridade:** a informação não é alterada de forma indevida. Ferida quando um
  atacante modifica dados ou registros.
- **Disponibilidade:** quem precisa consegue acessar quando precisa. Ferida por um
  ataque de negação de serviço, por exemplo.

## Avaliação de risco

Para comparar casos, o agente classifica sempre nos mesmos termos:

- **Impacto** (baixo / médio / alto): o quanto se perde se a falha for explorada.
- **Probabilidade** (baixa / média / alta): o quão fácil é explorar.
- **Severidade** (baixa / média / alta / crítica): o cruzamento dos dois. Impacto alto
  com probabilidade alta tende a severidade crítica.

## Referências que o agente cita

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web (inclui Injection,
  Broken Access Control, etc.). Boa para o estudante pesquisar a categoria da falha.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas de atacantes reais.
  Útil para nomear *como* uma falha seria explorada.

## Boas práticas de defesa

Princípios que orientam quase toda correção:

- **Validar e tratar toda entrada** do usuário; nunca confiar no que vem de fora.
- **Consultas parametrizadas** (prepared statements) no acesso a banco de dados.
- **Menor privilégio:** cada conta e serviço com só o acesso que precisa.
- **Nunca guardar segredo em texto claro:** senhas com hash + salt; chaves fora do código.
- **Manter sistemas atualizados** para fechar falhas conhecidas.
- **Defesa em profundidade:** várias camadas, para que uma falha sozinha não derrube tudo.
- **Registrar e monitorar** (logs) para detectar e investigar incidentes.

## Limites de atuação (ética)

O agente só analisa código e servidores de laboratório, de propriedade de quem pede,
e com autorização. Ele explica a exploração para ensinar a defesa, nunca para causar
dano a sistemas de terceiros.
