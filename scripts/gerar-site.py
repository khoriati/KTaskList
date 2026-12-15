#!/usr/bin/env python3
"""Gera o site estático do KTaskList (GitHub Pages) em dist/site/.

Uso: python3 scripts/gerar-site.py [pasta-de-saída]

Páginas, em pt-BR e en-US: início, política de privacidade e suporte. As imagens
vêm de docs/assets/ e docs/store/screenshots/. O workflow .github/workflows/pages.yml
roda este script e publica o resultado; nada gerado é versionado.

A política de privacidade daqui deve dizer o mesmo que docs/privacidade.md e
docs/en/privacy.md: ao mudar uma, mude as outras.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RAIZ / "dist" / "site"

REPO = "https://github.com/khoriati/KTaskList"
RELEASES = f"{REPO}/releases/latest"
ISSUES = f"{REPO}/issues"
LINKEDIN = "https://www.linkedin.com/in/khoriati"
ATUALIZADO = "2026-12-14"

CSS = """
:root{--fundo:#0f172a;--fundo2:#1e1b4b;--texto:#0f172a;--suave:#475569;--linha:#e2e8f0;--marca:#6366f1;--ciano:#22d3ee;--papel:#ffffff;--cartao:#f8fafc}
@media (prefers-color-scheme:dark){:root{--texto:#e2e8f0;--suave:#94a3b8;--linha:#1e293b;--papel:#0b1120;--cartao:#111a2e}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;color:var(--texto);background:var(--papel)}
a{color:var(--marca)}
img{max-width:100%;height:auto;display:block}
.faixa{background:linear-gradient(135deg,var(--fundo),var(--fundo2));color:#e2e8f0}
.conteudo{max-width:1040px;margin:0 auto;padding:0 24px}
.estreito{max-width:760px}
nav{display:flex;align-items:center;gap:20px;padding:18px 0;flex-wrap:wrap}
nav .marca{display:flex;align-items:center;gap:10px;font-weight:700;font-size:19px;color:#fff;text-decoration:none;margin-right:auto}
nav .marca span{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px;background:linear-gradient(135deg,var(--marca),var(--ciano));font-size:17px}
nav a{color:#cbd5e1;text-decoration:none;font-size:15px}
nav a:hover,nav a[aria-current]{color:#fff}
nav .idioma{border:1px solid #475569;border-radius:999px;padding:3px 12px}
.heroi{padding:36px 0 56px;text-align:center}
.heroi h1{font-size:clamp(30px,5vw,46px);line-height:1.15;margin:0 0 14px;color:#fff;letter-spacing:-.02em}
.heroi p{max-width:660px;margin:0 auto 26px;color:#cbd5e1;font-size:19px}
.botoes{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.botao{display:inline-block;padding:11px 22px;border-radius:10px;font-weight:600;text-decoration:none;font-size:16px}
.botao.primario{background:linear-gradient(135deg,var(--marca),#4f46e5);color:#fff}
.botao.secundario{border:1px solid #64748b;color:#e2e8f0}
.selos{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;margin:26px 0 0;padding:0;list-style:none;font-size:14px}
.selos li{border:1px solid #475569;border-radius:999px;padding:4px 14px;color:#e2e8f0}
.heroi img{margin:40px auto 0;border-radius:14px;box-shadow:0 24px 60px rgba(0,0,0,.45)}
main section{padding:52px 0}
main section+section{border-top:1px solid var(--linha)}
h2{font-size:28px;letter-spacing:-.01em;margin:0 0 10px}
h3{font-size:19px;margin:28px 0 6px}
.intro{color:var(--suave);margin:0 0 26px;max-width:700px}
.grade{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px}
.cartao{background:var(--cartao);border:1px solid var(--linha);border-radius:14px;padding:20px}
.cartao h3{margin:0 0 6px}
.cartao p{margin:0;color:var(--suave);font-size:15.5px}
.figura{border-radius:16px;margin:8px 0 0}
table{border-collapse:collapse;width:100%;margin:14px 0;font-size:15.5px}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--linha);vertical-align:top}
th{font-size:13px;text-transform:uppercase;letter-spacing:.04em;color:var(--suave)}
code,pre{font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
code{background:var(--cartao);border:1px solid var(--linha);border-radius:6px;padding:1px 6px;overflow-wrap:anywhere}
pre{background:var(--cartao);border:1px solid var(--linha);border-radius:12px;padding:14px 16px;overflow-x:auto}
pre code{border:0;padding:0;background:none}
.destaque{background:var(--cartao);border:1px solid var(--linha);border-left:4px solid var(--marca);border-radius:10px;padding:14px 18px;margin:18px 0}
.pagina{padding:44px 0 60px}
.pagina h1{font-size:34px;letter-spacing:-.02em;margin:0 0 6px}
.pagina .data{color:var(--suave);font-size:15px;margin:0 0 24px}
footer{border-top:1px solid var(--linha);padding:30px 0 44px;color:var(--suave);font-size:14.5px}
footer p{margin:0 0 8px}
"""

# ---------------------------------------------------------------- textos

T = {
    "pt": {
        "lang": "pt-BR", "outro": "English", "raiz": "", "outra_raiz": "en/",
        "nav": [("", "Início"), ("privacidade/", "Privacidade"), ("suporte/", "Suporte")],
        "par": {"": "", "privacidade/": "privacy/", "suporte/": "support/"},
        "titulo": "KTaskList — tarefas em mapa mental na barra de menu do Mac",
        "descricao": "Gerenciador de tarefas gratuito e de código aberto para macOS: mapa mental na barra de menu, notas em Markdown, lembretes e anexos. 100% local.",
        "h1": "Suas tarefas em um mapa mental, direto na barra de menu do Mac",
        "sub": "Veja projetos inteiros de relance, arraste ramos para reorganizar e mantenha notas, lembretes e anexos junto de cada item.",
        "baixar": "Baixar no GitHub", "codigo": "Ver o código-fonte",
        "selos": ["Gratuito", "Código aberto (MIT)", "100% local", "macOS 14+", "Em breve na Mac App Store"],
        "captura_alt": "Mapa mental do KTaskList com um projeto, sub-itens, lembretes e um item atrasado",
        "gratis_h": "Gratuito e de código aberto",
        "gratis_p": "Sem anúncios, sem compras dentro do app e sem assinatura. Todo o código está no GitHub sob a licença MIT: leia, audite, compile, modifique e redistribua à vontade.",
        "recursos_h": "Tudo o que um item precisa, em qualquer nível",
        "recursos_p": "Cada item — raiz ou sub-item — tem notas, lembrete, anexos e seus próprios sub-itens.",
        "recursos": [
            ("Mapa mental", "Arraste sub-árvores inteiras, reordene, recolha ramos e ajuste o zoom. Há também a visão em lista."),
            ("Notas em Markdown", "Editor visual: digite Markdown e veja o resultado formatado na hora."),
            ("Lembretes", "Hora exata ou só o dia, com adiar, concluir e aviso de atraso."),
            ("Anexos", "Selecione, arraste do Finder ou cole imagens direto no item."),
            ("Barra de menu", "Contador de pendentes sempre visível; um clique abre o painel."),
            ("Seus dados são seus", "Um arquivo JSON legível no seu Mac, com backup automático. Sem conta e sem nuvem."),
        ],
        "numeros_alt": "KTaskList em números: R$ 0, 0 contas, 0 requisições de rede, 0 permissões, 0 dependências externas, 39 testes automatizados",
        "numeros_h": "Privacidade por construção",
        "numeros_p": "O app não acessa a internet, não coleta dados e não pede permissões do sistema.",
        "numeros_link": "Ler a política de privacidade",
        "rodape": [
            f'Criado e mantido por <a href="{LINKEDIN}">Marcos Khoriati</a> · <a href="{REPO}">GitHub</a> · <a href="https://khori.com.br">khori.com.br</a>',
            f'Software distribuído "no estado em que se encontra", sem garantia de qualquer tipo, nos termos da <a href="{REPO}/blob/main/LICENSE">licença MIT</a>. Projeto independente, sem afiliação com a Apple Inc. Apple, Mac e macOS são marcas registradas da Apple Inc.',
            "© 2026 Marcos Khoriati",
        ],
    },
    "en": {
        "lang": "en", "outro": "Português", "raiz": "en/", "outra_raiz": "",
        "nav": [("", "Home"), ("privacy/", "Privacy"), ("support/", "Support")],
        "par": {"": "", "privacy/": "privacidade/", "support/": "suporte/"},
        "titulo": "KTaskList — tasks as a mind map in the Mac menu bar",
        "descricao": "Free and open-source task manager for macOS: a mind map in the menu bar, Markdown notes, reminders and attachments. 100% local.",
        "h1": "Your tasks as a mind map, right in the Mac menu bar",
        "sub": "See whole projects at a glance, drag branches to reorganize them, and keep notes, reminders and attachments next to each item.",
        "baixar": "Download on GitHub", "codigo": "View the source code",
        "selos": ["Free", "Open source (MIT)", "100% local", "macOS 14+", "Coming soon to the Mac App Store"],
        "captura_alt": "KTaskList mind map with a project, sub-items, reminders and an overdue item",
        "gratis_h": "Free and open source",
        "gratis_p": "No ads, no in-app purchases and no subscription. All the code is on GitHub under the MIT License: read it, audit it, build it, change it and redistribute it as you like. The app's interface is currently in Portuguese (Brazil).",
        "recursos_h": "Everything an item needs, at any level",
        "recursos_p": "Every item — root or sub-item — has notes, a reminder, attachments and its own sub-items.",
        "recursos": [
            ("Mind map", "Drag whole subtrees, reorder, collapse branches and zoom. There is a list view too."),
            ("Markdown notes", "Visual editor: type Markdown and see it formatted as you go."),
            ("Reminders", "Exact time or day only, with snooze, complete and overdue warnings."),
            ("Attachments", "Pick a file, drag from Finder or paste images straight into an item."),
            ("Menu bar", "Pending counter always in sight; one click opens the panel."),
            ("Your data is yours", "A readable JSON file on your Mac, with automatic backup. No account, no cloud."),
        ],
        "numeros_alt": "KTaskList by the numbers: $0, 0 accounts, 0 network requests, 0 permissions, 0 external dependencies, 39 automated tests",
        "numeros_h": "Private by design",
        "numeros_p": "The app does not access the internet, collects no data and asks for no system permissions.",
        "numeros_link": "Read the privacy policy",
        "rodape": [
            f'Created and maintained by <a href="{LINKEDIN}">Marcos Khoriati</a> · <a href="{REPO}">GitHub</a> · <a href="https://khori.com.br">khori.com.br</a>',
            f'Software provided "as is", without warranty of any kind, under the terms of the <a href="{REPO}/blob/main/LICENSE">MIT License</a>. Independent project, not affiliated with Apple Inc. Apple, Mac and macOS are trademarks of Apple Inc.',
            "© 2026 Marcos Khoriati",
        ],
    },
}

PRIVACIDADE = {
    "pt": f"""
<h1>Política de privacidade</h1>
<p class="data">Última atualização: {ATUALIZADO} · Vale para o KTaskList 1.0.0 e posteriores.</p>
<div class="destaque"><strong>O KTaskList não coleta, não transmite e não compartilha nenhum dado.</strong> Tudo o que você cria fica somente no seu Mac. Como o app é de código aberto, qualquer pessoa pode conferir essa afirmação no <a href="{REPO}">repositório</a>.</div>
<table>
<tr><th>Pergunta</th><th>Resposta</th></tr>
<tr><td>O app coleta dados pessoais?</td><td>Não</td></tr>
<tr><td>O app acessa a internet?</td><td>Não — o código não contém nenhuma chamada de rede</td></tr>
<tr><td>Há conta, cadastro ou login?</td><td>Não</td></tr>
<tr><td>Há telemetria, analytics ou relatórios de falha?</td><td>Não</td></tr>
<tr><td>Há anúncios ou rastreadores?</td><td>Não</td></tr>
<tr><td>Há SDKs ou bibliotecas de terceiros?</td><td>Não — apenas frameworks da Apple (SwiftUI, AppKit, Foundation)</td></tr>
<tr><td>O app pede permissões do sistema?</td><td>Não (nem notificações, contatos, calendário, câmera, microfone ou localização). Na versão da loja, o app só lê os arquivos e pastas que você escolhe ou arrasta</td></tr>
<tr><td>Os dados são vendidos ou compartilhados?</td><td>Não há dados em posse do autor para vender ou compartilhar</td></tr>
</table>
<h2>Quais dados existem e onde ficam</h2>
<p>Os dados são criados por você e gravados exclusivamente no seu computador, em <code>~/Library/Application Support/KTaskList/</code> (versão das Releases do GitHub) ou em <code>~/Library/Containers/br.com.khori.ktasklist/</code> (versão da Mac App Store, que roda no App Sandbox):</p>
<table>
<tr><th>Dado</th><th>Onde</th></tr>
<tr><td>Itens, notas, lembretes e metadados de anexos</td><td><code>tasks.json</code> e <code>tasks.backup.json</code></td></tr>
<tr><td>Cópias dos arquivos que você anexa</td><td><code>Attachments/</code></td></tr>
<tr><td>Preferências (visão, zoom, filtros, limite de níveis)</td><td><code>UserDefaults</code>, domínio <code>br.com.khori.ktasklist</code></td></tr>
</table>
<p>O autor não tem acesso a nenhum desses arquivos. Se você usa backup do sistema (Time Machine, iCloud Drive para a pasta de usuário ou ferramentas de terceiros), esses serviços podem copiar a pasta de dados de acordo com as políticas <strong>deles</strong>; isso é configurado por você, fora do KTaskList.</p>
<h2>Links e anexos</h2>
<p>Links <code>http</code>, <code>https</code> e <code>mailto</code> que você escreve nas notas são abertos, ao clicar, no seu navegador ou app de e-mail padrão; a navegação a partir daí é regida pela política do site ou serviço de destino. Anexos são abertos pelo app padrão do macOS para aquele tipo de arquivo.</p>
<h2>Como apagar seus dados</h2>
<p>Remova o app e a pasta de dados:</p>
<pre><code>rm -rf "/Applications/KTaskList.app"
rm -rf "$HOME/Library/Application Support/KTaskList"       # versão das Releases
rm -rf "$HOME/Library/Containers/br.com.khori.ktasklist"    # versão da Mac App Store
defaults delete br.com.khori.ktasklist</code></pre>
<h2>Crianças</h2>
<p>O KTaskList não coleta dados de ninguém, inclusive de crianças.</p>
<h2>Alterações nesta política</h2>
<p>Mudanças são registradas no <a href="{REPO}/commits/main/docs/privacidade.md">histórico do repositório</a>. Se algum dia uma versão passar a usar rede (por exemplo, sincronização opcional), esta política será atualizada <strong>antes</strong> do lançamento.</p>
<h2>Contato</h2>
<p>Dúvidas e solicitações: <a href="{ISSUES}">issues no GitHub</a>. Autor: <a href="{LINKEDIN}">Marcos Khoriati</a>.</p>
""",
    "en": f"""
<h1>Privacy policy</h1>
<p class="data">Last updated: {ATUALIZADO} · Applies to KTaskList 1.0.0 and later.</p>
<div class="destaque"><strong>KTaskList does not collect, transmit or share any data.</strong> Everything you create stays on your Mac only. Because the app is open source, anyone can verify this statement in the <a href="{REPO}">repository</a>.</div>
<table>
<tr><th>Question</th><th>Answer</th></tr>
<tr><td>Does the app collect personal data?</td><td>No</td></tr>
<tr><td>Does the app access the internet?</td><td>No — the code contains no network calls</td></tr>
<tr><td>Is there an account, sign-up or login?</td><td>No</td></tr>
<tr><td>Is there telemetry, analytics or crash reporting?</td><td>No</td></tr>
<tr><td>Are there ads or trackers?</td><td>No</td></tr>
<tr><td>Are there third-party SDKs or libraries?</td><td>No — only Apple frameworks (SwiftUI, AppKit, Foundation)</td></tr>
<tr><td>Does the app ask for system permissions?</td><td>No (no notifications, contacts, calendar, camera, microphone or location). In the store version, the app only reads the files and folders you pick or drag in</td></tr>
<tr><td>Is data sold or shared?</td><td>The author holds no data to sell or share</td></tr>
</table>
<h2>What data exists and where it lives</h2>
<p>The data is created by you and written exclusively to your computer, in <code>~/Library/Application Support/KTaskList/</code> (GitHub Releases version) or in <code>~/Library/Containers/br.com.khori.ktasklist/</code> (Mac App Store version, which runs in the App Sandbox):</p>
<table>
<tr><th>Data</th><th>Where</th></tr>
<tr><td>Items, notes, reminders and attachment metadata</td><td><code>tasks.json</code> and <code>tasks.backup.json</code></td></tr>
<tr><td>Copies of the files you attach</td><td><code>Attachments/</code></td></tr>
<tr><td>Preferences (view, zoom, filters, level limit)</td><td><code>UserDefaults</code>, domain <code>br.com.khori.ktasklist</code></td></tr>
</table>
<p>The author has no access to any of these files. If you use system backup (Time Machine, iCloud Drive for your user folder, or third-party tools), those services may copy the data folder according to <strong>their</strong> policies; that is configured by you, outside KTaskList.</p>
<h2>Links and attachments</h2>
<p><code>http</code>, <code>https</code> and <code>mailto</code> links you write in notes open, when clicked, in your default browser or mail app; browsing from there is governed by the policy of the destination site or service. Attachments are opened by the default macOS app for that file type.</p>
<h2>How to delete your data</h2>
<p>Remove the app and the data folder:</p>
<pre><code>rm -rf "/Applications/KTaskList.app"
rm -rf "$HOME/Library/Application Support/KTaskList"       # Releases version
rm -rf "$HOME/Library/Containers/br.com.khori.ktasklist"    # Mac App Store version
defaults delete br.com.khori.ktasklist</code></pre>
<h2>Children</h2>
<p>KTaskList collects no data from anyone, including children.</p>
<h2>Changes to this policy</h2>
<p>Changes are recorded in the <a href="{REPO}/commits/main/docs/en/privacy.md">repository history</a>. If a future version ever uses the network (for example, optional sync), this policy will be updated <strong>before</strong> the release.</p>
<h2>Contact</h2>
<p>Questions and requests: <a href="{ISSUES}">GitHub Issues</a>. Author: <a href="{LINKEDIN}">Marcos Khoriati</a>.</p>
""",
}

SUPORTE = {
    "pt": f"""
<h1>Suporte</h1>
<p class="data">O KTaskList é gratuito e de código aberto; o suporte é feito pela comunidade no GitHub.</p>
<div class="destaque">Encontrou um problema ou tem uma sugestão? <a href="{ISSUES}/new">Abra uma issue no GitHub</a>. Informe a versão do macOS, a versão do app (menu ⋯ → Sobre o KTaskList) e os passos para reproduzir.</div>
<h2>Perguntas frequentes</h2>
<h3>Onde está o app depois de abrir?</h3>
<p>O KTaskList vive na barra de menu e não aparece no Dock. Procure o ícone de lista de tarefas no canto superior direito da tela. Se a barra estiver cheia, o macOS pode ocultar ícones: feche outros itens da barra.</p>
<h3>Onde ficam meus dados?</h3>
<p>Somente no seu Mac. Use o menu ⋯ → <strong>Mostrar pasta de dados</strong> para abri-la no Finder. Detalhes na <a href="../privacidade/">política de privacidade</a>.</p>
<h3>Como trago os dados da versão baixada no GitHub para a versão da Mac App Store?</h3>
<p>Abra <strong>Configurações</strong> (⌘,) → <strong>Dados</strong> → <strong>Importar de outra pasta…</strong> e escolha a pasta antiga (<code>~/Library/Application Support/KTaskList</code>). A importação só acrescenta: nada é substituído e a pasta de origem não é alterada.</p>
<h3>O lembrete "só o dia" não apareceu quando liguei o Mac.</h3>
<p>Ative <strong>Iniciar com o login</strong> no menu ⋯. Sem o app em execução não há quem dispare o alerta.</p>
<h3>O app abriu vazio.</h3>
<p>O arquivo <code>tasks.json</code> não pôde ser lido. O original foi preservado como <code>tasks.corrupt-&lt;data&gt;.json</code> na pasta de dados, e há um <code>tasks.backup.json</code> com o último arquivo carregado com sucesso. Com o app fechado, renomeie o backup para <code>tasks.json</code>.</p>
<h3>O app é mesmo gratuito?</h3>
<p>Sim. Não há anúncios, compras dentro do app nem assinatura, e o <a href="{REPO}">código-fonte</a> é aberto sob a licença MIT.</p>
<h2>Documentação</h2>
<p>O <a href="{REPO}#readme">README</a> traz o guia de uso completo, os atalhos de teclado e a solução de problemas.</p>
<h2>Contato</h2>
<p>Autor: <a href="{LINKEDIN}">Marcos Khoriati no LinkedIn</a>.</p>
""",
    "en": f"""
<h1>Support</h1>
<p class="data">KTaskList is free and open source; support is community-based on GitHub.</p>
<div class="destaque">Found a problem or have a suggestion? <a href="{ISSUES}/new">Open an issue on GitHub</a> (English or Portuguese). Include your macOS version, the app version (⋯ menu → Sobre o KTaskList) and the steps to reproduce.</div>
<h2>Frequently asked questions</h2>
<h3>Where is the app after I open it?</h3>
<p>KTaskList lives in the menu bar and does not appear in the Dock. Look for the checklist icon at the top right of the screen. If the bar is full, macOS may hide icons: close other menu bar items.</p>
<h3>Is the interface available in English?</h3>
<p>Not yet: the interface is currently in Portuguese (Brazil). Localization contributions are welcome.</p>
<h3>Where is my data?</h3>
<p>Only on your Mac. Use the ⋯ menu → <strong>Mostrar pasta de dados</strong> (<em>Show data folder</em>) to open it in Finder. Details in the <a href="../privacy/">privacy policy</a>.</p>
<h3>How do I bring data from the GitHub download into the Mac App Store version?</h3>
<p>Open <strong>Settings</strong> (⌘,) → <strong>Dados</strong> → <strong>Importar de outra pasta…</strong> (<em>Import from another folder</em>) and pick the old folder (<code>~/Library/Application Support/KTaskList</code>). Import only adds: nothing is replaced and the source folder is left untouched.</p>
<h3>A "day only" reminder did not show up when I turned on my Mac.</h3>
<p>Turn on <strong>Iniciar com o login</strong> (<em>Launch at login</em>) in the ⋯ menu. Without the app running there is nothing to fire the alert.</p>
<h3>The app opened empty.</h3>
<p><code>tasks.json</code> could not be read. The original was preserved as <code>tasks.corrupt-&lt;date&gt;.json</code> in the data folder, and there is a <code>tasks.backup.json</code> with the last file loaded successfully. With the app closed, rename the backup to <code>tasks.json</code>.</p>
<h3>Is the app really free?</h3>
<p>Yes. There are no ads, no in-app purchases and no subscription, and the <a href="{REPO}">source code</a> is open under the MIT License.</p>
<h2>Documentation</h2>
<p>The <a href="{REPO}/blob/main/README.en.md">README</a> has the full usage guide, keyboard shortcuts and troubleshooting.</p>
<h2>Contact</h2>
<p>Author: <a href="{LINKEDIN}">Marcos Khoriati on LinkedIn</a>.</p>
""",
}

# ---------------------------------------------------------------- montagem


def pagina(idioma: str, caminho: str, titulo: str, descricao: str, corpo: str, heroi: str = "") -> str:
    """Monta uma página. `caminho` é relativo à raiz do idioma ('' ou 'privacidade/')."""
    t = T[idioma]
    profundidade = (t["raiz"] + caminho).count("/")
    base = "../" * profundidade  # volta até a raiz do site
    raiz_idioma = base + t["raiz"]
    atual = ' aria-current="page"'
    links = "".join(
        f'<a href="{raiz_idioma}{destino}"{atual if destino == caminho else ""}>{rotulo}</a>'
        for destino, rotulo in t["nav"]
    )
    outro = base + t["outra_raiz"] + t["par"][caminho]
    rodape = "".join(f"<p>{linha}</p>" for linha in t["rodape"])
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:image" content="https://khoriati.github.io/KTaskList/assets/01-mapa.png">
<link rel="icon" type="image/svg+xml" href="{base}assets/AppIcon.svg">
<link rel="stylesheet" href="{base}assets/site.css">
</head>
<body>
<header class="faixa">
<div class="conteudo">
<nav>
<a class="marca" href="{raiz_idioma}"><span>✓</span>KTaskList</a>
{links}
<a class="idioma" href="{outro}" hreflang="{T['en' if idioma == 'pt' else 'pt']['lang']}">{t['outro']}</a>
</nav>
{heroi}
</div>
</header>
<main>
{corpo}
</main>
<footer><div class="conteudo">{rodape}</div></footer>
</body>
</html>
"""


def inicio(idioma: str) -> str:
    t = T[idioma]
    base = "../" * t["raiz"].count("/")
    sufixo = idioma
    selos = "".join(f"<li>{s}</li>" for s in t["selos"])
    heroi = f"""<div class="heroi">
<h1>{t['h1']}</h1>
<p>{t['sub']}</p>
<div class="botoes"><a class="botao primario" href="{RELEASES}">{t['baixar']}</a><a class="botao secundario" href="{REPO}">{t['codigo']}</a></div>
<ul class="selos">{selos}</ul>
<img src="{base}assets/01-mapa.png" alt="{t['captura_alt']}" width="1280" height="800">
</div>"""
    cartoes = "".join(f'<div class="cartao"><h3>{a}</h3><p>{b}</p></div>' for a, b in t["recursos"])
    privacidade = t["nav"][1][0]
    corpo = f"""<section><div class="conteudo">
<h2>{t['gratis_h']}</h2>
<p class="intro">{t['gratis_p']}</p>
<div class="botoes" style="justify-content:flex-start"><a class="botao primario" href="{REPO}">github.com/khoriati/KTaskList</a></div>
</div></section>
<section><div class="conteudo">
<h2>{t['recursos_h']}</h2>
<p class="intro">{t['recursos_p']}</p>
<div class="grade">{cartoes}</div>
</div></section>
<section><div class="conteudo">
<h2>{t['numeros_h']}</h2>
<p class="intro">{t['numeros_p']} <a href="{privacidade}">{t['numeros_link']}</a>.</p>
<img class="figura" src="{base}assets/numeros-{sufixo}.svg" alt="{t['numeros_alt']}" width="1280" height="452">
</div></section>"""
    return pagina(idioma, "", t["titulo"], t["descricao"], corpo, heroi)


def interna(idioma: str, caminho: str, html: str) -> str:
    t = T[idioma]
    rotulo = dict(t["nav"])[caminho]
    corpo = f'<div class="conteudo estreito pagina">{html}</div>'
    return pagina(idioma, caminho, f"{rotulo} — KTaskList", t["descricao"], corpo)


def main() -> None:
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    ativos = SAIDA / "assets"
    ativos.mkdir(parents=True)
    (ativos / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    for origem in [*sorted((RAIZ / "docs" / "assets").glob("*.svg")),
                   *sorted((RAIZ / "docs" / "store" / "screenshots").glob("*.png")),
                   RAIZ / "Resources" / "AppIcon.svg"]:
        shutil.copy2(origem, ativos / origem.name)
    (SAIDA / ".nojekyll").write_text("", encoding="utf-8")

    paginas = {
        "index.html": inicio("pt"),
        "privacidade/index.html": interna("pt", "privacidade/", PRIVACIDADE["pt"]),
        "suporte/index.html": interna("pt", "suporte/", SUPORTE["pt"]),
        "en/index.html": inicio("en"),
        "en/privacy/index.html": interna("en", "privacy/", PRIVACIDADE["en"]),
        "en/support/index.html": interna("en", "support/", SUPORTE["en"]),
    }
    for nome, html in paginas.items():
        destino = SAIDA / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(html, encoding="utf-8")
        print(f"gerado: {destino.relative_to(SAIDA)}")
    print(f"Site em: {SAIDA}")


if __name__ == "__main__":
    main()
