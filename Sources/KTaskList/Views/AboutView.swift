import AppKit
import SwiftUI

/// Janela "Sobre o KTaskList": versão, licença, autoria, links e aviso legal.
struct AboutView: View {
    /// Identificador da cena `Window` declarada em `KTaskListApp`.
    static let sceneID = "about"

    var body: some View {
        VStack(spacing: 14) {
            Image(nsImage: NSApp.applicationIconImage)
                .resizable()
                .frame(width: 84, height: 84)
                .accessibilityHidden(true)

            VStack(spacing: 4) {
                Text(AppInfo.name)
                    .font(.title.weight(.semibold))
                Text("Versão \(AppInfo.versionDescription())")
                    .font(.callout)
                    .foregroundStyle(.secondary)
                    .textSelection(.enabled)
                Text(AppInfo.tagline)
                    .font(.callout)
                    .foregroundStyle(.secondary)
            }

            HStack(spacing: 8) {
                Badge(text: "Gratuito", systemImage: "gift")
                Badge(text: "Código aberto", systemImage: "chevron.left.forwardslash.chevron.right")
                Badge(text: "Licença \(AppInfo.license)", systemImage: "checkmark.seal")
            }

            Text("Sem anúncios, sem compras e sem assinatura. Seus dados ficam só neste Mac: o app não acessa a internet e não coleta nada.")
                .font(.callout)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)

            Divider()

            VStack(alignment: .leading, spacing: 8) {
                LinkRow(title: "Código-fonte no GitHub", detail: "github.com/khoriati/KTaskList",
                        systemImage: "chevron.left.forwardslash.chevron.right", url: AppInfo.repositoryURL)
                LinkRow(title: "Relatar um problema ou sugerir algo", detail: "Issues no GitHub",
                        systemImage: "ladybug", url: AppInfo.issuesURL)
                LinkRow(title: "Política de privacidade", detail: "Nenhum dado é coletado",
                        systemImage: "hand.raised", url: AppInfo.privacyURL)
                LinkRow(title: "Licença \(AppInfo.license)", detail: "Texto completo",
                        systemImage: "doc.text", url: AppInfo.licenseURL)
            }
            .frame(maxWidth: .infinity, alignment: .leading)

            Divider()

            VStack(alignment: .leading, spacing: 8) {
                Text("Créditos")
                    .font(.headline)
                Text("Criado e mantido por \(AppInfo.author), com Swift, SwiftUI e AppKit, sem bibliotecas de terceiros.")
                    .font(.callout)
                    .fixedSize(horizontal: false, vertical: true)
                LinkRow(title: "\(AppInfo.author) no LinkedIn", detail: "linkedin.com/in/khoriati",
                        systemImage: "person.crop.square", url: AppInfo.linkedInURL)
                LinkRow(title: "Site", detail: "khori.com.br",
                        systemImage: "globe", url: AppInfo.websiteURL)
            }
            .frame(maxWidth: .infinity, alignment: .leading)

            Divider()

            Text("Software distribuído \"no estado em que se encontra\", sem garantia de qualquer tipo, nos termos da licença \(AppInfo.license). Mantenha backups da pasta de dados. Projeto independente, sem afiliação com a Apple Inc.")
                .font(.caption)
                .foregroundStyle(.secondary)
                .multilineTextAlignment(.center)
                .fixedSize(horizontal: false, vertical: true)

            Text(AppInfo.copyright)
                .font(.caption)
                .foregroundStyle(.secondary)
        }
        .padding(24)
        .frame(width: 420)
        .onAppear { NSApp.activate(ignoringOtherApps: true) }
    }
}

/// Etiqueta curta em cápsula (gratuito, código aberto, licença).
private struct Badge: View {
    let text: String
    let systemImage: String

    var body: some View {
        Label(text, systemImage: systemImage)
            .font(.caption.weight(.medium))
            .padding(.horizontal, 9)
            .padding(.vertical, 4)
            .background(Color.accentColor.opacity(0.14), in: Capsule())
    }
}

/// Linha clicável que abre um link no navegador padrão.
private struct LinkRow: View {
    let title: String
    let detail: String
    let systemImage: String
    let url: URL

    var body: some View {
        Link(destination: url) {
            HStack(spacing: 10) {
                Image(systemName: systemImage)
                    .frame(width: 20)
                VStack(alignment: .leading, spacing: 1) {
                    Text(title)
                    Text(detail)
                        .font(.caption)
                        .foregroundStyle(.secondary)
                }
                Spacer(minLength: 8)
                Image(systemName: "arrow.up.right")
                    .font(.caption)
                    .foregroundStyle(.tertiary)
            }
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .help(url.absoluteString)
    }
}
