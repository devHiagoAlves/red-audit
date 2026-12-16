# RedAudit

Analisador de logs de autenticação em Python, criado como projeto de estudo em Blue Team e SOC.

Esta é a versão 1 do projeto. Ele ainda vai crescer, com novas análises e um relatório mais completo.

A ideia é simples: ler um arquivo de log, encontrar as tentativas de login que falharam e contar quantas vezes cada IP aparece. Isso ajuda a enxergar comportamento suspeito, como várias tentativas repetidas vindas do mesmo endereço, que é um sinal clássico de força bruta.

## Como funciona

O script `RedAudit.py`:

1. Abre o arquivo `auth.log`.
2. Procura as linhas com `Failed password`.
3. Localiza a palavra `from` em cada linha e pega o IP que vem logo depois.
4. Conta as tentativas por IP usando um dicionário.
5. Mostra o resultado no terminal.

## Como executar

Com o Python 3 instalado, rode na pasta do projeto:

No Linux ou macOS:

```bash
python3 RedAudit.py
```

No Windows:

```powershell
python RedAudit.py
```

## Exemplo de saída

Usando o `auth.log` de exemplo deste repositório:

```text
{'192.168.1.50': 3, '203.0.113.8': 1}
```

Isso significa que o IP `192.168.1.50` teve 3 tentativas de login que falharam, enquanto o IP `203.0.113.8` teve 1.

![Saída do RedAudit no terminal](saida-terminal.png)

## Arquivos

- `RedAudit.py`: código do analisador.
- `auth.log`: log fictício de treino, com logins aceitos e tentativas que falharam.

## Próximos passos

- Alertar quando um IP passar de um limite de tentativas.
- Contar também os usuários alvo das tentativas.
- Gerar um relatório em arquivo, com data e hora da análise.
- Tratar linhas de usuário inválido e outros formatos de log.

## Contexto

Projeto feito durante meus estudos de Segurança da Informação, com foco em SOC: analisar o alerta, verificar comportamento anormal, registrar o ocorrido e classificar a gravidade. O log deste repositório é fictício e serve só para treino.
