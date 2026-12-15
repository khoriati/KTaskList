import SwiftUI

/// Janela de Configurações (⌘,).
struct SettingsView: View {
    @EnvironmentObject private var settings: AppSettings
    @EnvironmentObject private var store: TaskStore
    @Environment(\.openWindow) private var openWindow
    @State private var importMessage: String?
    @State private var importFailed = false

    var body: some View {
        Form {
            Section("Estrutura") {
                Stepper(value: $settings.maxSubLevels, in: AppSettings.subLevelsRange) {
                    LabeledContent("Sub-níveis permitidos", value: "\(settings.maxSubLevels)")
                }
                Text("Itens raiz podem ter sub-itens até \(settings.maxSubLevels) nível(is) abaixo. Reduzir o limite não apaga itens existentes, apenas impede criar/mover para mais fundo.")
                    .font(.caption)
                    .foregroundStyle(.secondary)
            }
            Section("Exibição") {
                Toggle("Mostrar itens concluídos", isOn: $settings.showCompleted)
                Picker("Visualização padrão", selection: $settings.viewMode) {
                    ForEach(AppSettings.ViewMode.allCases) { mode in
                        Label(mode.title, systemImage: mode.systemImage).tag(mode)
                    }
                }
                Slider(value: $settings.mapZoom, in: AppSettings.zoomRange, step: AppSettings.zoomStep) {
                    Text("Zoom do mapa (\(Int((settings.mapZoom * 100).rounded()))%)")
                }
            }
            Section("Dados") {
                LabeledContent("Pasta") {
                    Text(store.baseDirectory.path)
                        .font(.caption)
                        .foregroundStyle(.secondary)
                        .lineLimit(2)
                        .truncationMode(.middle)
                }
                Button("Mostrar no Finder") { store.revealDataFolder() }
                Button("Importar de outra pasta…", action: importFromFolder)
                Text("Acrescenta os itens de outra pasta de dados do KTaskList (por exemplo, a da versão baixada fora da loja). Nada é substituído: itens que já existem aqui são ignorados.")
                    .font(.caption)
                    .foregroundStyle(.secondary)
                if let importMessage {
                    Label(importMessage, systemImage: importFailed ? "exclamationmark.triangle" : "checkmark.circle")
                        .font(.caption)
                        .foregroundStyle(importFailed ? .red : .secondary)
                }
            }
            Section("Sobre") {
                LabeledContent("Versão", value: AppInfo.versionDescription())
                LabeledContent("Licença", value: "\(AppInfo.license) · gratuito e de código aberto")
                Button("Sobre o KTaskList…") { openWindow(id: AboutView.sceneID) }
            }
        }
        .formStyle(.grouped)
        .frame(width: 440)
        .fixedSize(horizontal: false, vertical: true)
    }

    /// Escolhe uma pasta de dados antiga e acrescenta os itens dela. No sandbox, é a
    /// escolha no painel que dá ao app acesso de leitura à pasta.
    private func importFromFolder() {
        let panel = NSOpenPanel()
        panel.canChooseDirectories = true
        panel.canChooseFiles = false
        panel.allowsMultipleSelection = false
        panel.prompt = "Importar"
        panel.message = "Escolha a pasta que contém o tasks.json a importar."
        panel.directoryURL = AppInfo.unsandboxedDataDirectory
        guard panel.runModal() == .OK, let folder = panel.url else { return }
        do {
            let summary = try store.importTasks(fromFolder: folder)
            importFailed = false
            importMessage = Self.describe(summary)
        } catch {
            importFailed = true
            importMessage = error.localizedDescription
        }
    }

    static func describe(_ summary: TaskStore.ImportSummary) -> String {
        if summary.imported == 0 {
            return summary.skipped == 0
                ? "A pasta escolhida não tem itens."
                : "Nada a importar: os \(summary.skipped) item(ns) raiz já existem aqui."
        }
        var parts = ["\(summary.imported) item(ns) raiz importado(s)"]
        if summary.attachments > 0 { parts.append("\(summary.attachments) anexo(s) copiado(s)") }
        if summary.skipped > 0 { parts.append("\(summary.skipped) já existente(s) ignorado(s)") }
        return parts.joined(separator: ", ") + "."
    }
}
