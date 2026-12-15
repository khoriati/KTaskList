import Foundation

/// Identidade do app exibida na tela Sobre: versão, autoria e links públicos.
enum AppInfo {
    static let name = "KTaskList"
    static let author = "Marcos Khoriati"
    static let license = "MIT"
    static let tagline = "Tarefas em mapa mental, direto na barra de menu."
    static let copyright = "© 2026 Marcos Khoriati"

    static let repositoryURL = URL(string: "https://github.com/khoriati/KTaskList")!
    static let issuesURL = URL(string: "https://github.com/khoriati/KTaskList/issues")!
    static let licenseURL = URL(string: "https://github.com/khoriati/KTaskList/blob/main/LICENSE")!
    static let privacyURL = URL(string: "https://github.com/khoriati/KTaskList/blob/main/docs/privacidade.md")!
    static let linkedInURL = URL(string: "https://www.linkedin.com/in/khoriati")!
    static let websiteURL = URL(string: "https://khori.com.br")!

    /// "1.1.0 (2)" a partir do Info.plist; "desenvolvimento" quando roda fora de um bundle
    /// (`swift run`), em que não há Info.plist.
    static func versionDescription(info: [String: Any]? = Bundle.main.infoDictionary) -> String {
        guard let short = info?["CFBundleShortVersionString"] as? String, !short.isEmpty else {
            return "desenvolvimento"
        }
        if let build = info?["CFBundleVersion"] as? String, !build.isEmpty {
            return "\(short) (\(build))"
        }
        return short
    }

    /// Verdadeiro quando o processo roda no App Sandbox (build da Mac App Store).
    static var isSandboxed: Bool {
        ProcessInfo.processInfo.environment["APP_SANDBOX_CONTAINER_ID"] != nil
    }

    /// Pasta pessoal real do usuário. No sandbox `NSHomeDirectory()` aponta para o
    /// contêiner do app; aqui vem o caminho de `/Users/<nome>`.
    static var realHomeDirectory: URL {
        if let entry = getpwuid(getuid()), let dir = entry.pointee.pw_dir {
            return URL(fileURLWithPath: String(cString: dir), isDirectory: true)
        }
        return FileManager.default.homeDirectoryForCurrentUser
    }

    /// Onde a versão distribuída fora da loja (sem sandbox) guarda os dados.
    static var unsandboxedDataDirectory: URL {
        realHomeDirectory.appendingPathComponent("Library/Application Support/KTaskList", isDirectory: true)
    }
}
