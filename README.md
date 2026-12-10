# ⚖️ Calculadora de Prazos Processuais (TJCE e JFCE)

Calculadora de prazos processuais em **dias úteis**, segundo o Código de Processo Civil, com os feriados e pontos facultativos do **Tribunal de Justiça do Ceará (TJCE)** e da **Justiça Federal no Ceará (JFCE / TRF5)**.

## 💡 Por que este projeto existe

Sou assessor jurídico e estou aprendendo Python para automatizar tarefas repetitivas da minha rotina de trabalho.

Contar um prazo processual parece simples, mas cada contagem exige conferir fins de semana, feriados nacionais, feriados móveis, a suspensão de fim de ano e os pontos facultativos de cada tribunal. Esses calendários não são iguais: a Semana Santa, por exemplo, começa na quarta-feira na Justiça Federal e na quinta-feira no TJCE. Um único dia contado errado pode significar um prazo perdido.

Este projeto automatiza essa contagem e reúne, num só lugar, as regras do CPC e os calendários oficiais dos tribunais, com as fontes citadas para conferência. Foi também o meu primeiro projeto em Python, e escolhi resolver um problema real do meu dia a dia.

## ✨ O que ele faz

- Conta o prazo em **dias úteis** (CPC, art. 219)
- **Exclui o dia do começo** e **inclui o do vencimento** (CPC, art. 224)
- Suspende a contagem de **20/12 a 20/01** (CPC, art. 220)
- Considera os **feriados nacionais** de qualquer ano
- Calcula os **feriados móveis** (Carnaval, Semana Santa e Corpus Christi) a partir da data da Páscoa
- Aplica o calendário **próprio de cada tribunal**. Exemplo: na Justiça Federal, a Semana Santa começa na quarta-feira (Lei 5.010/66); no TJCE, na quinta
- Aceita a data com ou sem barras (`10/12/2026` ou `10122026`) e avisa quando a entrada é inválida

## ▶️ Como usar

Requisito: [Python 3](https://www.python.org/downloads/) instalado.

```bash
python calculadora.py
```

Exemplo de execução:

```
Tribunal (TJCE, JFCE): TJCE
Data da intimação (dd/mm/aaaa): 24/03/2026
Prazo em dias: 1
[Tribunal de Justiça do Ceará]
Vencimento (dias úteis): 26/03/2026 (quinta-feira)
Deseja calcular outro prazo? (s/n): n
Obrigado por usar a calculadora!
```

Aqui, o dia 25/03 (Data Magna do Ceará) foi pulado.

## 🧪 Casos conferidos

| Tribunal | Intimação | Prazo | Vencimento | O que demonstra |
|---|---|---|---|---|
| TJCE | 24/03/2026 | 1 | 26/03/2026 | feriado estadual (Data Magna) |
| TJCE | 31/03/2026 | 1 | 01/04/2026 | no TJCE, a quarta-feira da Semana Santa é dia útil |
| JFCE | 31/03/2026 | 1 | 06/04/2026 | na Justiça Federal, a Semana Santa vai de quarta a domingo |
| JFCE | 10/08/2026 | 1 | 12/08/2026 | 11 de agosto (Lei 5.010/66) |
| TJCE | 13/02/2026 | 1 | 19/02/2026 | Carnaval e Quarta-feira de Cinzas |
| TJCE | 10/12/2026 | 15 | 02/02/2027 | suspensão de 20/12 a 20/01 |

## 📚 Fontes

- **CPC:** arts. 219, 220 e 224
- **TJCE:** [Portaria nº 2924/2025](https://www.tjce.jus.br/atos_normativos/portaria-n-2924-2025/) (feriados e pontos facultativos de jan/2026 a jan/2027), alterada pelas Portarias nº [1169/2026](https://www.tjce.jus.br/atos_normativos/portaria-no-1169-2026/) e [2428/2026](https://www.tjce.jus.br/atos_normativos/portaria-no-2428-2026/)
- **Justiça Federal:** Lei nº 5.010/66, art. 62, e o [Ato TRF5 nº 626/2025](https://www.trf5.jus.br/index.php/feriados)
- **Páscoa:** algoritmo de Meeus/Jones/Butcher

## ⚠️ Limitações conhecidas

> **Esta é uma ferramenta de estudo e apoio. Ela não substitui a conferência do prazo no calendário oficial do tribunal.**

- **Calendário conferido até:** dezembro de 2026. As datas definidas por portarias anuais (como o ponto facultativo após Corpus Christi) estão cadastradas apenas para 2026.
- **JFCE:** ainda não confirmei se os dias 19/03 (São José) e 25/03 (Data Magna do Ceará) suspendem o expediente na Justiça Federal no Ceará. Por isso, eles não estão sendo considerados.
- **Quarta-feira de Cinzas:** o expediente começa às 14h, mas o programa trata o dia inteiro como não útil (CPC, art. 224, § 1º).
- **Feriados municipais:** não estão incluídos, por exemplo o aniversário de Fortaleza (13/04, só na Comarca de Fortaleza).
- **Suspensões extraordinárias** (falhas no sistema eletrônico, portarias de última hora) não podem ser previstas.
- **Ainda não calcula:** prazo em dobro e contagem em meses ou anos.

## 🚀 Próximos passos

- [ ] Testes automatizados com `pytest`
- [ ] Prazo em dobro (Fazenda Pública, Defensoria e litisconsortes com procuradores diferentes)
- [ ] Contagem de prazos em meses e anos
- [ ] Mais tribunais (TRT7, TJPE...)
- [ ] Escolha da comarca, para considerar feriados municipais
- [ ] Versão web, para usar pelo navegador

## 👤 Autor

Pedro Cacau, aprendendo um pouco sobre programação · [LinkedIn](https://www.linkedin.com/in/pedro-cacau/)
