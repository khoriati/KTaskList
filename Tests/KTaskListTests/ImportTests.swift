import XCTest
@testable import KTaskList

/// Importação dos itens de outra pasta de dados (migração para a versão em sandbox).
@MainActor
final class ImportTests: XCTestCase {
    private var tempDir: URL!
    private var sourceDir: URL!
    private var suiteName = ""
    private var settings: AppSettings!

    override func setUp() async throws {
        let root = FileManager.default.temporaryDirectory
            .appendingPathComponent("ktasklist-tests-\(UUID().uuidString)", isDirectory: true)
        tempDir = root.appendingPathComponent("destino", isDirectory: true)
        sourceDir = root.appendingPathComponent("origem", isDirectory: true)
        try FileManager.default.createDirectory(at: tempDir, withIntermediateDirectories: true)
        try FileManager.default.createDirectory(
            at: sourceDir.appendingPathComponent("Attachments"), withIntermediateDirectories: true)
        suiteName = "ktasklist-tests-\(UUID().uuidString)"
        settings = AppSettings(defaults: UserDefaults(suiteName: suiteName)!)
    }

    override func tearDown() async throws {
        UserDefaults.standard.removePersistentDomain(forName: suiteName)
        try? FileManager.default.removeItem(at: tempDir.deletingLastPathComponent())
    }

    private let sourceJSON = #"""
    [
      {"id":"11111111-1111-1111-1111-111111111111","title":"Projeto antigo",
       "attachments":[{"id":"AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA","fileName":"AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA.txt","displayName":"nota.txt"}],
       "subtasks":[{"id":"22222222-2222-2222-2222-222222222222","title":"Filho"}]},
      {"id":"33333333-3333-3333-3333-333333333333","title":"Casa"}
    ]
    """#

    private func writeSource() throws {
        try sourceJSON.data(using: .utf8)!.write(to: sourceDir.appendingPathComponent("tasks.json"))
        try Data("conteúdo".utf8).write(
            to: sourceDir.appendingPathComponent("Attachments/AAAAAAAA-AAAA-AAAA-AAAA-AAAAAAAAAAAA.txt"))
    }

    func testImportAppendsTreesAndCopiesAttachments() throws {
        try writeSource()
        let store = TaskStore(settings: settings, baseDirectory: tempDir)
        _ = store.addTask(title: "Já existente")

        let summary = try store.importTasks(fromFolder: sourceDir)

        XCTAssertEqual(summary, TaskStore.ImportSummary(imported: 2, skipped: 0, attachments: 1))
        XCTAssertEqual(store.tasks.map(\.title), ["Já existente", "Projeto antigo", "Casa"])
        XCTAssertEqual(store.tasks[1].subtasks.first?.title, "Filho")
        let attachment = try XCTUnwrap(store.tasks[1].attachments.first)
        XCTAssertEqual(try String(contentsOf: store.fileURL(for: attachment), encoding: .utf8), "conteúdo")
        // A origem permanece intacta.
        XCTAssertTrue(FileManager.default.fileExists(atPath: sourceDir.appendingPathComponent("tasks.json").path))
    }

    func testImportIsRepeatableWithoutDuplicating() throws {
        try writeSource()
        let store = TaskStore(settings: settings, baseDirectory: tempDir)
        try store.importTasks(fromFolder: sourceDir)

        let again = try store.importTasks(fromFolder: sourceDir)

        XCTAssertEqual(again, TaskStore.ImportSummary(imported: 0, skipped: 2, attachments: 0))
        XCTAssertEqual(store.tasks.count, 2)
    }

    func testImportRejectsInvalidSources() throws {
        let store = TaskStore(settings: settings, baseDirectory: tempDir)
        XCTAssertThrowsError(try store.importTasks(fromFolder: sourceDir)) {
            XCTAssertEqual($0 as? TaskStore.ImportError, .missingDataFile)
        }
        XCTAssertThrowsError(try store.importTasks(fromFolder: tempDir)) {
            XCTAssertEqual($0 as? TaskStore.ImportError, .sameFolder)
        }
        try Data("não é json".utf8).write(to: sourceDir.appendingPathComponent("tasks.json"))
        XCTAssertThrowsError(try store.importTasks(fromFolder: sourceDir)) {
            XCTAssertEqual($0 as? TaskStore.ImportError, .unreadable)
        }
        XCTAssertTrue(store.tasks.isEmpty)
    }

    func testVersionDescription() {
        XCTAssertEqual(AppInfo.versionDescription(info: nil), "desenvolvimento")
        XCTAssertEqual(
            AppInfo.versionDescription(info: ["CFBundleShortVersionString": "1.1.0", "CFBundleVersion": "2"]),
            "1.1.0 (2)")
        XCTAssertEqual(AppInfo.versionDescription(info: ["CFBundleShortVersionString": "1.1.0"]), "1.1.0")
    }
}
