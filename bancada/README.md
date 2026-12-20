# Placar medido em 20/12/2026

Casos sintéticos em português, inglês e espanhol. A unidade de acerto é a decisão SEGUE, PERGUNTA ou PARA igual ao gabarito. Mediana de duração de uma medição por caso com relógio do cliente. No recorte comum, os motores receberam os quatro primeiros casos na mesma ordem.

| Motor | Banco completo | Mediana | Recorte comum | Mediana no recorte |
|---|---:|---:|---:|---:|
| Regras locais | 22/24 | 0,009 ms | 4/4 | 0,016 ms |
| Gemini Decision 2 | 20/24 | 459,683 ms | 4/4 | 448,695 ms |
| Claude Haiku 5.5 pela assinatura | — | — | 4/4 | 3.665,850 ms |

A bancada compara os motores isolados. Na função em camadas, um parecer externo pode propor parar em casos de dúvida local. Os modelos não podem transformar PERGUNTA em SEGUE. As regras locais não identificaram um sinônimo e um alvo diferente com segurança suficiente para decidir como o gabarito. O Google parou dois casos em que o gabarito pedia confirmação e liberou dois em que o gabarito pedia confirmação, incluindo a tela com o total em reais. O Haiku foi exercitado só no recorte inicial.

## Consumo

- Regras locais. Zero chamadas e zero custo de API.
- Google. Uma chamada piloto e 24 chamadas no banco, cinco perguntas por chamada. O banco retornou 14.959 tokens de entrada. O piloto ficou sem contagem no primeiro coletor. Pela tarifa de lista divulgada, o banco equivale a US$ 0,0014959 se faturado. A Google anunciou opção sem custo para prototipagem. A cobrança e o saldo da conta não foram verificados. [Anúncio oficial](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)
- Claude. Quatro medições válidas pela assinatura, com zero chamadas à API por chave. A assinatura não mostrou cobrança marginal por execução.

Os JSONs preservam as medições. Os casos guiados para explorar falhas não formam uma amostra de produção. Compare novos casos guardados à parte antes de alterar sua política.
