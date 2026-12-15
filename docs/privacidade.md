# Política de privacidade do KTaskList

**Português (Brasil)** · [English](en/privacy.md)

Última atualização: 2026-12-14 · Vale para o KTaskList 1.0.0 e posteriores.

## Resumo

**O KTaskList não coleta, não transmite e não compartilha nenhum dado.** Tudo o
que você cria fica somente no seu Mac. Como o app é de código aberto, qualquer
pessoa pode conferir essa afirmação em
<https://github.com/khoriati/KTaskList>.

```mermaid
flowchart LR
    voce(["Você"]) --> app["KTaskList"]
    app --> disco[("Pasta de dados<br/>no seu Mac")]
    app x--x fora["Servidores · analytics · anunciantes · terceiros"]
    style fora stroke:#d33,stroke-dasharray: 5 4,color:#d33
```

| Pergunta | Resposta |
|---|---|
| O app coleta dados pessoais? | Não |
| O app acessa a internet? | Não — o código não contém nenhuma chamada de rede |
| Há conta, cadastro ou login? | Não |
| Há telemetria, analytics ou relatórios de falha? | Não |
| Há anúncios ou rastreadores? | Não |
| Há SDKs ou bibliotecas de terceiros? | Não — apenas frameworks da Apple (SwiftUI, AppKit, Foundation) |
| O app pede permissões do sistema? | Não (nem notificações, contatos, calendário, câmera, microfone ou localização). Na versão da loja, o app só lê os arquivos e pastas que você escolhe ou arrasta |
| Os dados são vendidos ou compartilhados? | Não há dados em posse do autor para vender ou compartilhar |

## Quais dados existem e onde ficam

Os dados são criados por você e gravados exclusivamente no seu computador, em
`~/Library/Application Support/KTaskList/` (versão das Releases do GitHub) ou em
`~/Library/Containers/br.com.khori.ktasklist/` (versão da Mac App Store, que roda
no App Sandbox):

| Dado | Onde |
|---|---|
| Itens, notas, lembretes e metadados de anexos | `tasks.json` e `tasks.backup.json` |
| Cópias dos arquivos que você anexa | `Attachments/` |
| Preferências (visão, zoom, filtros, limite de níveis) | `UserDefaults`, domínio `br.com.khori.ktasklist` |

O autor não tem acesso a nenhum desses arquivos. Se você usa backup do sistema
(Time Machine, iCloud Drive para a pasta de usuário ou ferramentas de terceiros),
esses serviços podem copiar a pasta de dados de acordo com as políticas **deles**;
isso é configurado por você, fora do KTaskList.

## Links e anexos

- Links `http`, `https` e `mailto` que você escreve nas notas são abertos, ao
  clicar, no seu navegador ou app de e-mail padrão. A navegação a partir daí é
  regida pela política do site ou serviço de destino.
- Anexos são abertos pelo app padrão do macOS para aquele tipo de arquivo.

## Como apagar seus dados

Remova o app e a pasta de dados:

```bash
rm -rf "/Applications/KTaskList.app"
rm -rf "$HOME/Library/Application Support/KTaskList"       # versão das Releases
rm -rf "$HOME/Library/Containers/br.com.khori.ktasklist"    # versão da Mac App Store
defaults delete br.com.khori.ktasklist
```

## Crianças

O KTaskList não coleta dados de ninguém, inclusive de crianças.

## Alterações nesta política

Mudanças são registradas no histórico deste arquivo no
[repositório](https://github.com/khoriati/KTaskList/commits/main/docs/privacidade.md)
e no [CHANGELOG](../CHANGELOG.md). Se algum dia uma versão passar a usar rede
(por exemplo, sincronização opcional), esta política será atualizada **antes** do
lançamento.

## Contato

- Dúvidas e solicitações: [issues no GitHub](https://github.com/khoriati/KTaskList/issues)
- Autor: Marcos Khoriati — [linkedin.com/in/khoriati](https://www.linkedin.com/in/khoriati)
