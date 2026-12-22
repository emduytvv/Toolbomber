// Bảng điều khiển: phát macro vào các bản game đã chọn (Macro), đánh máy Đấu trường liên tục (BOT 800) hoặc theo cặp
// chủ/phụ (Cặp 2 tab), có công tắc bật tắt.
// Build: ./build_app.sh  -> SacNuocTool.app
import SwiftUI
import AppKit
import UniformTypeIdentifiers

let DIR = NSString(string: "~/SacNuocAutoClick").expandingTildeInPath
let AUTOSAVE = "\(DIR)/macro_gan_nhat.json"   // bản ghi mới nhất, mở tool là nạp lại
let MUTE = "\(DIR)/mute"  // có file này: mọi bản game (mở bằng tool, bộ tự bấm mới) tắt tiếng
let PAIRSAVE = "\(DIR)/cap_gan_nhat.json"     // bản ghi cặp 2 tab mới nhất
let BOT800 = "\(DIR)/bot800.json"  // BOT 800: macro đánh máy map Đấu loại 2 (đã tối ưu, không ghi đè khi GHI)
// những gì phải chuẩn bị trong game để macro BOT 800 chạy đúng (macro bấm mù theo giờ, sai một thứ là trận hỏng)
let BOT800_DIEU_KIEN: [(String, String)] = [
    ("Nhân vật", "Siêu Lucy (tốc độ 6, macro đo theo tốc độ này)"),
    ("Chế độ", "Đấu trường: đánh 1 máy (tool tự tạo phòng + thêm máy)"),
    ("Map", "Đấu loại 2 (tool tự chọn trong CHỌN BẢN ĐỒ)"),
    ("Máy (đối thủ)", "level Bình thường: 1 dame là chết (không khiên, không kim). Level Cực khó (6 dame) thì macro không thắng được"),
    ("Ô vật phẩm 1", "Khoan (mỗi trận dùng 2)"),
    ("Ô vật phẩm 2", "Lò xo (mỗi trận dùng 2: nhảy qua 2 ô)"),
    ("Ô vật phẩm 3", "Đinh bẫy (mỗi trận dùng 1)"),
    ("Ô vật phẩm 5", "Nhân sâm (mỗi trận dùng 1)"),
    ("Ô vật phẩm 4, 6", "tuỳ ý, macro không dùng"),
    ("Phím trong game", "Space = đặt bóng; số phụ 1–5 = ô vật phẩm 1–5; S/W = đi xuống/lên (mặc định của game)"),
    ("Đồ", "lúc bật: món < 5000 thì tự mua 7 × 999 bằng vàng, rồi tự xếp ô 1, 2, 3, 5 (không mua trong lúc treo)"),
    ("Cửa sổ game", "800×632, không thu nhỏ (bị che vẫn được)"),
    ("Mở game", "bằng nút \"Đăng nhập\" của tool (để bấm chuột ngầm được)"),
    ("Kênh", "đang ở sảnh một kênh bất kỳ, hoặc phòng chờ"),
    ("Spawn", "tự nhận trên / dưới (macro ghi ở spawn TRÊN, DƯỚI phát bản đảo)"),
    ("Một vòng", "khoảng 7,2 s / trận (F5 → thắng 5,8 s, tạo phòng 1,4 s)"),
]
// BOT 2000: đánh máy Cực khó ở map Sự kiện 2 (script ở BomberTool/bot2000, ghi chú: bot2000/GHI_CHU.md)
let BOT2000 = NSHomeDirectory() + "/BomberTool/bot2000/bot2000.py"
let BOT2000_DIEU_KIEN: [(String, String)] = [
    ("Nhân vật", "Siêu Lucy (đường tới lỗ đen tính theo tốc độ này)"),
    ("Chế độ", "Đấu trường: đánh 1 máy (bị văng / bỏ trận thì tool tự tạo phòng + thêm máy)"),
    ("Map", "Sự kiện 2 (tool tự chọn trong CHỌN BẢN ĐỒ, nhóm Sự kiện)"),
    ("Máy (đối thủ)", "level Cực khó (tool tự bấm mũi tên LEVEL lên tới chữ \"Cực khó\")"),
    ("Ô vật phẩm 1", "Bóng điều khiển x3 (đặt rồi Space là nổ)"),
    ("Ô vật phẩm 2", "Đinh bẫy x3 (đặt rồi Space là nổ ngay)"),
    ("Ô vật phẩm 4", "Khiên tự động x2 (dự phòng)"),
    ("Ô vật phẩm 5", "Khiên x2 (bật trước mỗi lần nổ)"),
    ("Ô vật phẩm 6", "Khiên Plus x3 (bật trước mỗi lần nổ)"),
    ("Đồ", "lúc bật: món < 500 thì tự mua 999 bằng vàng, rồi tự xếp ô 1–6 (không mua trong lúc treo)"),
    ("Cửa sổ game", "800×632, không thu nhỏ (bị che vẫn được)"),
    ("Mở game", "bằng nút \"Đăng nhập\" của tool (để bấm chuột ngầm được)"),
    ("Số tab", "mọi tab bật \"Phát\" đều treo, mỗi tab 1 bot riêng"),
    ("Một trận", "thắng khoảng 30–35 s; hết 6 lần nổ mà máy chưa chết thì bỏ trận, tạo phòng lại (~4 s)"),
]
// Tài khoản (15/12/2026): người dùng điền ở mục "Tài khoản"; lưu ở BomberTool/treo/tai_khoan.json (quyền 600, chỉ trên
// máy này). Đăng nhập bằng treo/dang_nhap.py (gõ tài khoản / mật khẩu vào màn đăng nhập, vào kênh). Ghi chú: SANH.md
let TREO = NSHomeDirectory() + "/BomberTool/treo"
let TAIKHOAN = TREO + "/tai_khoan.json"
let MOGAME = NSHomeDirectory() + "/BomberTool/dylib/mo_game.sh"  // mở game kèm dylib BomberTool (chuột trái + phải)
// phiên đăng nhập game tự lưu (mọi tab dùng chung): xoá trắng trước khi mở tab mới, kẻo tab mới vào nick cũ và đá tab cũ
let SESSION = NSHomeDirectory() + "/Library/Application Support/BoomViet/data/BoomViet/session.txt"

struct Nick: Codable, Identifiable {
    var id = UUID()
    var tk = ""
    var mk = ""
    var kenh = 6
    var pid: Int32 = 0  // tab game sẽ đăng nhập nick này (không lưu)
    enum CodingKeys: String, CodingKey { case ten, tai_khoan, mat_khau, kenh }
    init() {}
    init(from d: Decoder) throws {
        let c = try d.container(keyedBy: CodingKeys.self)
        tk = (try? c.decode(String.self, forKey: .tai_khoan)) ?? ""
        mk = (try? c.decode(String.self, forKey: .mat_khau)) ?? ""
        kenh = (try? c.decode(Int.self, forKey: .kenh)) ?? 6
    }
    func encode(to e: Encoder) throws {
        var c = e.container(keyedBy: CodingKeys.self)
        try c.encode(tk, forKey: .ten); try c.encode(tk, forKey: .tai_khoan); try c.encode(mk, forKey: .mat_khau); try c.encode(kenh, forKey: .kenh)
    }
}

// Vàng cày được (15/12/2026): đếm trận thắng trong log × vàng mỗi trận theo level máy (BOTS.md); số vàng thật lấy từ
// dòng "[mua đồ] vàng: …" lúc bật tool. Tổng cộng dồn lưu ở file này (mở lại app vẫn còn), khoá: tài khoản viết thường
let VANG = TREO + "/vang.json"
let VANG_BOT2000 = 2000, VANG_BOT800 = 800  // BOT 2000 đánh máy Cực khó, BOT 800 đánh máy Thường
struct VangNick: Codable {
    var ten = ""          // tên hiện (tài khoản như người dùng gõ)
    var vang = 0          // vàng cày được (ước tính theo trận thắng)
    var thang = 0         // số trận thắng
    var giay = 0.0        // thời gian treo (chỉ lúc bot đang chạy)
    var vangCo: Int? = nil     // số vàng thật đọc được lần gần nhất
    var vangLuc: String? = nil // lúc đọc (HH:mm)
    var sauDoc = 0             // vàng thắng thêm từ lần đọc vàng thật đó (vàng hiện tại = vangCo + sauDoc)
    var kieu = ""              // kiểu treo đang đếm ("BOT 2000" / "BOT 800"): đổi kiểu thì tổng tính lại từ 0
    init() {}
    init(from d: Decoder) throws {  // file cũ thiếu khoá nào thì lấy mặc định
        let c = try d.container(keyedBy: CodingKeys.self)
        ten = try c.decodeIfPresent(String.self, forKey: .ten) ?? ""
        vang = try c.decodeIfPresent(Int.self, forKey: .vang) ?? 0
        thang = try c.decodeIfPresent(Int.self, forKey: .thang) ?? 0
        giay = try c.decodeIfPresent(Double.self, forKey: .giay) ?? 0
        vangCo = try c.decodeIfPresent(Int.self, forKey: .vangCo)
        vangLuc = try c.decodeIfPresent(String.self, forKey: .vangLuc)
        sauDoc = try c.decodeIfPresent(Int.self, forKey: .sauDoc) ?? 0
        kieu = try c.decodeIfPresent(String.self, forKey: .kieu) ?? ""
    }
}

let TRANGTHAI = TREO + "/trang_thai.json"  // dang_nhap.py ghi: nick nào ở tab nào, đã đăng nhập chưa, lỗi gì
struct NickState: Decodable { var pid: Int32?; var trang_thai: String?; var loi: String? }

let SCRIPTS = "macro.py play|bot2000/bot2000.py|treo/chuan_bi.py"  // tiến trình treo (pgrep -f, regex; không gồm macro.py rec)
// BOT 800: trước khi phát macro, mỗi tab chạy chuan_bi.py (mua đồ: món < 5000 thì 7 × 999 bằng vàng; xếp ô 1–6)
let CHUANBI = TREO + "/chuan_bi.py"
let PAIR_SCRIPT = "macro.py cap|cap/cap.py"    // tiến trình cặp 2 tab (cũ: macro.py cap; mới: BomberTool/cap/cap.py), công tắc riêng
let CAP = NSHomeDirectory() + "/BomberTool/cap/cap.py"  // tool cặp mới (map Golem truy đuổi), ghi chú: BomberTool/cap/GHI_CHU.md

struct Game: Identifiable, Hashable {
    let pid: Int32
    let cmdFile: String?  // file lệnh của bộ tự bấm; nil = bản này mở không kèm bộ tự bấm
    var id: Int32 { pid }
    // số bản lúc mở bằng autoclick.sh: command.txt = bản 1, commandN.txt = bản N
    var name: String {
        guard let f = cmdFile.map({ ($0 as NSString).lastPathComponent }) else { return "Mở ngoài tool" }
        return "Bản " + (f == "command.txt" ? "1" : f.dropFirst("command".count).dropLast(".txt".count))
    }
    var label: String { "\(name) · PID \(pid)" }
    func show() { NSRunningApplication(processIdentifier: pid)?.activate() }  // đưa cửa sổ game này lên trước
}

@discardableResult
func sh(_ args: [String]) -> String {
    let p = Process()
    p.executableURL = URL(fileURLWithPath: args[0])
    p.arguments = Array(args.dropFirst())
    let pipe = Pipe()
    p.standardOutput = pipe
    p.standardError = FileHandle.nullDevice
    guard (try? p.run()) != nil else { return "" }
    let data = pipe.fileHandleForReading.readDataToEndOfFile()
    p.waitUntilExit()
    return String(decoding: data, as: UTF8.self)
}

func listGames() -> [Game] {
    sh(["/usr/bin/pgrep", "-f", "SacNuocOnline.app/Contents/MacOS"])
        .split(whereSeparator: \.isNewline).compactMap { Int32($0) }
        .map { pid in
            let env = sh(["/bin/ps", "eww", "-p", "\(pid)"])
            let file = env.split(whereSeparator: { $0 == " " || $0.isNewline })
                .first { $0.hasPrefix("AUTOCLICK_FILE=") }
                .map { String($0.dropFirst("AUTOCLICK_FILE=".count)) }
            return Game(pid: pid, cmdFile: file)
        }
}

final class Model: ObservableObject {
    @Published var games: [Game] = []
    @Published var bombOn: Set<Int32> = []       // bản được chọn phát macro (công tắc "Phát")
    @Published var clickingPids: Set<Int32> = [] // bản đang tự bấm thật (có file lệnh)
    @Published var macroPath = [2: AUTOSAVE, 3: PAIRSAVE]  // file macro đang dùng của kiểu 2 / kiểu 3
    @Published var macroInfo: [Int: String] = [:]
    @Published var pairs: [[Int32]] = [[0, 0]]  // các cặp [tab chủ, tab phụ]; 0 = chưa chọn. Cặp 1 cũng là cặp để GHI
    @Published var gap = UserDefaults.standard.object(forKey: "gap") as? Double ?? 8.5 {  // macro: nghỉ giữa các lần lặp, nhớ qua lần mở sau
        didSet { UserDefaults.standard.set(gap, forKey: "gap") }
    }
    @Published var spawnOn = UserDefaults.standard.object(forKey: "spawnOn") as? Bool ?? true {  // Macro: nhận diện spawn trên/dưới
        didSet { UserDefaults.standard.set(spawnOn, forKey: "spawnOn") }
    }
    @Published var playMode = UserDefaults.standard.object(forKey: "playMode") as? Int ?? 4 {  // BẬT TOOL chạy: 2 = Macro, 4 = BOT 800
        didSet { UserDefaults.standard.set(playMode, forKey: "playMode") }
    }
    @Published var tab = UserDefaults.standard.object(forKey: "playMode") as? Int ?? 4  // mục đang xem: 2 Macro, 3 Cặp 2 tab, 4 BOT 800 (chỉ đổi phần hiện)
    @Published var recording = false
    @Published var recMode = 2        // đang ghi cho Macro (2) hay Cặp 2 tab (3)
    @Published var pairOn = false
    @Published var recPid: Int32 = 0  // nick ghi macro: chỉ ghi phím bấm vào bản này
    @Published var running = false
    @Published var muted = FileManager.default.fileExists(atPath: MUTE)
    @Published var log: [String] = []
    @Published var pairLog: [String] = []  // nhật ký riêng của cửa sổ Cặp 2 tab
    @Published var nicks: [Nick] = {  // mục Tài khoản: sửa ô nào là lưu file ngay
        guard let d = FileManager.default.contents(atPath: TAIKHOAN), let n = try? JSONDecoder().decode([Nick].self, from: d), !n.isEmpty else { return [Nick()] }
        return n
    }() { didSet { saveNicks() } }
    @Published var nickState: [String: NickState] = [:]  // khoá: tài khoản viết thường
    @Published var khoaNick = UserDefaults.standard.bool(forKey: "khoaNick") {  // khoá ô tài khoản / mật khẩu, nhớ qua lần mở sau
        didSet { UserDefaults.standard.set(khoaNick, forKey: "khoaNick") }
    }

    @Published var vangTong: [String: VangNick] = {  // cộng dồn qua các lần bật, lưu file
        guard let d = FileManager.default.contents(atPath: VANG), let v = try? JSONDecoder().decode([String: VangNick].self, from: d) else { return [:] }
        return v
    }()
    @Published var vangPhien: [String: VangNick] = [:]  // từ lúc BẬT TOOL lần này
    private var dangTreo: [String: Process] = [:]  // nick -> tiến trình đang treo nick đó (đếm giờ khi còn chạy)
    private var lanDem = Date()
    private var demLuu = 0

    private var seen: Set<Int32> = []
    private var lanBat = 0  // tăng mỗi lần tắt / bật lại: bước chuẩn bị BOT 800 xong muộn thì biết đã bị tắt
    private var daChuanBi: Set<Int32> = []  // tab đã chuẩn bị BOT 800 xong trong lần mở app này (đổi thông số không chạy lại)
    private var procs: [Process] = []  // tiến trình treo: BOT 2000 mỗi tab 1 tiến trình, BOT 800 / Macro 1 tiến trình
    private var recProc: Process?
    private var pairProcs: [Process] = []  // mỗi cặp 1 tiến trình cap.py
    private var timer: Timer?

    init() {
        refresh()
        for (m, def) in [2: AUTOSAVE, 3: PAIRSAVE] {  // nạp lại file macro mở lần trước (tắt bảng / restart máy vẫn nhớ)
            let last = UserDefaults.standard.string(forKey: "macro\(m)") ?? def
            loadMacro(FileManager.default.fileExists(atPath: last) ? last : def, m)
        }
        loadMacro(BOT800, 4)
        if CommandLine.arguments.contains("--on") { DispatchQueue.main.async { self.turnOn() } }  // mở là bật luôn
        // --cap CHỦ PHỤ [CHỦ PHỤ ...]: mở là chọn sẵn các cặp và bật cặp luôn
        if let i = CommandLine.arguments.firstIndex(of: "--cap") {
            let p = CommandLine.arguments[(i + 1)...].compactMap { Int32($0) }
            if p.count >= 2 { pairs = stride(from: 0, to: p.count - 1, by: 2).map { [p[$0], p[$0 + 1]] } }
            DispatchQueue.main.async { self.startPair() }
        }
        // tắt app (từ cửa sổ nào cũng vậy): dừng hết script, đang ghi thì lưu
        NotificationCenter.default.addObserver(forName: NSApplication.willTerminateNotification, object: nil, queue: .main) { [weak self] _ in
            guard let self else { return }
            self.stopScript()
            self.stopPair()
            if self.recording { self.toggleRec(self.recMode) }
        }
        timer = Timer.scheduledTimer(withTimeInterval: 2, repeats: true) { [weak self] _ in self?.refresh() }
    }

    func refresh() {
        demGio()
        games = listGames()
        if let d = FileManager.default.contents(atPath: TRANGTHAI), let st = try? JSONDecoder().decode([String: NickState].self, from: d) { nickState = st }
        let pids = Set(games.map(\.pid))
        for p in pids.subtracting(seen) { bombOn.insert(p) }  // bản mới mở: mặc định bật "Phát"
        seen = pids
        bombOn.formIntersection(pids)
        let order = games.map(\.pid)
        if !pids.contains(recPid) { recPid = order.first ?? 0 }
        for i in pairs.indices { for j in 0..<2 where pairs[i][j] != 0 && !pids.contains(pairs[i][j]) { pairs[i][j] = 0 } }  // tab đã tắt
        if pairs == [[0, 0]] && order.count >= 2 { pairs = [[order[0], order[1]]] }  // mặc định: 2 tab đầu
        clickingPids = Set(games.filter { g in g.cmdFile.map { FileManager.default.fileExists(atPath: $0) } ?? false }.map(\.pid))
        running = procs.contains { $0.isRunning } || !sh(["/usr/bin/pgrep", "-f", SCRIPTS]).isEmpty
        recording = recProc?.isRunning ?? false
        pairOn = pairProcs.contains { $0.isRunning } || !sh(["/usr/bin/pgrep", "-f", PAIR_SCRIPT]).isEmpty
    }

    func toggle(_ set: ReferenceWritableKeyPath<Model, Set<Int32>>, _ pid: Int32, _ on: Bool) {
        if on { self[keyPath: set].insert(pid) } else { self[keyPath: set].remove(pid) }
        apply()
    }

    // đang bật thì áp dụng ngay lựa chọn / thông số mới
    func apply() { if running { turnOn() } }

    func turnOn() {
        if !running { vangPhien = [:] }  // bật mới (không phải áp dụng lại thông số): bắt đầu đếm lần bật này
        stopClicks()
        startScript()
        refresh()
    }

    func turnOff() {
        daChuanBi = []  // tắt hẳn rồi bật lại: BOT 800 chuẩn bị lại (kiểm đồ, chọn Đấu loại 2)
        stopScript()
        stopClicks()
        addLog("đã tắt hết")
        refresh()
    }

    // macro tự bấm F5 = BẮT ĐẦU, không cần bộ tự bấm chuột: xoá file lệnh để bộ tự bấm (nếu còn) đứng yên
    func stopClicks() {
        for g in games { if let f = g.cmdFile { try? FileManager.default.removeItem(atPath: f) } }
    }

    var pairPids: Set<Int32> { pairOn ? Set(pairs.joined()) : [] }  // tab đang chạy cặp: không phát macro thường
    var orderedPids: [Int32] { games.map(\.pid).filter { bombOn.contains($0) && !pairPids.contains($0) } }

    func startScript() {
        stopScript()
        let pids = orderedPids
        guard !pids.isEmpty else { addLog("chưa chọn bản nào phát macro"); return }
        guard !recording else { addLog("đang ghi - dừng ghi trước khi phát"); return }
        if playMode == 5 {  // BOT 2000: 1 tab, script nhìn màn (Quartz + OpenCV) nên chạy bằng python của .venv
            // mỗi tab bật "Phát" chạy 1 BOT 2000 riêng (mỗi nick tự mua đồ, xếp ô, tạo phòng); log có tên nick ở đầu dòng
            for pid in pids {
                let ten = nicks.first { nickState[$0.tk.lowercased()]?.pid == pid }?.tk ?? "tab \(pid)"
                addLog("bật BOT 2000: \(ten)")
                if let p = launch([BOT2000, "\(pid)"], python: "\(DIR)/.venv/bin/python", tag: "[\(ten)]") { procs.append(p); running = true; batDauDem(ten, p, "BOT 2000") }
            }
            return
        }
        // BOT 800: trước hết chuẩn bị từng tab (mua đồ + xếp ô), xong hết mới phát macro trên các tab chuẩn bị được
        if playMode == 4 {
            let can = pids.filter { !daChuanBi.contains($0) }
            if !can.isEmpty {
                let lan = lanBat
                var con = can.count
                addLog("BOT 800: chuẩn bị \(can.count) tab (mua đồ thiếu, xếp ô 1–6)")
                for pid in can {
                    let ten = nicks.first { nickState[$0.tk.lowercased()]?.pid == pid }?.tk ?? "tab \(pid)"
                    guard let p = launch([CHUANBI, "\(pid)", "bot800"], python: "\(DIR)/.venv/bin/python", tag: "[\(ten)]") else { con -= 1; continue }
                    procs.append(p); running = true
                    p.terminationHandler = { [weak self] q in
                        DispatchQueue.main.async {
                            guard let self, self.lanBat == lan else { return }  // đã tắt / bật lại trong lúc chuẩn bị
                            if q.terminationStatus == 0 { self.daChuanBi.insert(pid) } else { self.addLog("[\(ten)] chưa đủ đồ: bỏ tab này khỏi BOT 800") }
                            con -= 1
                            if con == 0 { self.phatMacro(pids.filter { self.daChuanBi.contains($0) }) }
                        }
                    }
                }
                if con == 0 { phatMacro(pids.filter { daChuanBi.contains($0) }) }
                return
            }
        }
        phatMacro(pids)
    }

    func phatMacro(_ pids: [Int32]) {
        procs.removeAll { !$0.isRunning }
        guard !pids.isEmpty else { addLog("không còn tab nào treo được"); running = false; return }
        // BOT 800: nhận diện spawn + thắng xong tự THOÁT RA, tạo lại phòng Đấu loại 2 (cửa sổ game 800x632)
        let bot = playMode == 4, spawn = bot || spawnOn
        let args = ["\(DIR)/macro.py", "play", bot ? BOT800 : macroPath[2]!, "0", "80", "\(gap)"] + pids.map { "\($0)" }
            + (spawn ? ["--spawn"] : []) + (bot ? ["--taophong"] : [])
        addLog(bot ? "bật BOT 800" : "bật Macro")
        // nhận diện spawn cần Quartz + numpy: chạy bằng python của .venv trong thư mục tool
        if let p = launch(args, python: spawn ? "\(DIR)/.venv/bin/python" : "/usr/bin/python3") {
            procs.append(p); running = true
            if bot { for pid in pids { batDauDem(tenNick(pid), p, "BOT 800") } }
        }
    }

    func startPair() {
        stopPair()
        let all = Array(pairs.joined())
        guard !all.contains(0), Set(all).count == all.count else { addLog("mỗi cặp chọn đủ tab chủ + tab phụ, không tab nào trùng", 3); return }
        guard !recording else { addLog("đang ghi - dừng ghi trước khi phát", 3); return }
        // tool cặp mới: cap.py PHỤ CHÍNH (nhìn màn, tự dựng phòng, tự mời); cặp = [chính (ăn vàng), phụ (chủ phòng, Xu)]
        for (i, c) in pairs.enumerated() {
            // tag = tên nick chính: dòng "[vàng cặp] vàng: N" của tool được tính vào nick đó (dòng 💰)
            if let p = launch([CAP, "\(c[1])", "\(c[0])"], 3, python: "\(DIR)/.venv/bin/python", tag: "[\(tenNick(c[0]))]") {
                pairProcs.append(p); batDauDem(tenNick(c[0]), p, "Cặp 2 tab")
            }
        }
        pairOn = !pairProcs.isEmpty
        apply()  // tab cặp ra khỏi đặt bom / macro thường
    }

    func stopPair() {
        pairProcs.forEach { $0.terminate() }
        pairProcs = []
        sh(["/usr/bin/pkill", "-f", PAIR_SCRIPT])
        pairOn = false
    }

    func turnOffPair() { stopPair(); addLog("đã tắt cặp", 3); apply() }  // tab cặp quay lại phát macro thường nếu đang bật "Phát"
    func applyPair() { if pairOn { startPair() } }

    // mở thêm 1 bản game kèm bộ tự bấm (dylib BomberTool: chuột trái + phải), lấy số bản nhỏ nhất chưa dùng
    func openGame() {
        let used = Set(games.compactMap { $0.cmdFile.map { ($0 as NSString).lastPathComponent } })
        let n = games.isEmpty ? 1 : (2...).first { !used.contains("command\($0).txt") }!
        if !games.isEmpty, FileManager.default.fileExists(atPath: SESSION) {  // đã có tab: tab mới dừng ở màn đăng nhập
            try? Data().write(to: URL(fileURLWithPath: SESSION))
            addLog("xoá phiên đăng nhập đã lưu: tab mới dừng ở màn đăng nhập (bấm Đăng nhập ở mục Tài khoản)")
        }
        addLog(sh(["/bin/zsh", MOGAME, "\(n)"]).trimmingCharacters(in: .whitespacesAndNewlines))
        refresh()
    }

    func saveNicks() {
        guard let d = try? JSONEncoder().encode(nicks) else { return }
        try? FileManager.default.createDirectory(atPath: TREO, withIntermediateDirectories: true)
        FileManager.default.createFile(atPath: TAIKHOAN, contents: d, attributes: [.posixPermissions: 0o600])
    }

    // tab game của nick (còn chạy) hoặc nil
    func game(of n: Nick) -> Game? {
        guard let pid = nickState[n.tk.lowercased()]?.pid else { return nil }
        return games.first { $0.pid == pid }
    }
    // (chữ, màu) trạng thái hiện dưới tên nick
    func status(of n: Nick) -> (String, Color) {
        let st = nickState[n.tk.lowercased()]
        if let p = loginProcs[n.tk], p.isRunning { return ("⏳ đang đăng nhập…", .orange) }
        if st?.trang_thai == "loi" { return ("✕ " + (st?.loi ?? "lỗi"), .red) }
        if st?.trang_thai == "da_dang_nhap", let g = game(of: n) { return ("● đã đăng nhập · \(g.label)", .green) }
        return ("○ chưa đăng nhập", .secondary)
    }

    private var loginProcs: [String: Process] = [:]  // nick đang đăng nhập: bấm thêm thì bỏ qua

    // bấm Đăng nhập: tool tự mở tab game mới (xoá phiên đã lưu để tab cũ không bị đá) rồi gõ tài khoản, vào Kênh 6
    func login(_ i: Int) {
        guard i < nicks.count else { return }
        let n = nicks[i]
        guard !n.tk.isEmpty, !n.mk.isEmpty else { addLog("điền tài khoản và mật khẩu trước"); return }
        if let p = loginProcs[n.tk], p.isRunning { addLog("\(n.tk) đang đăng nhập, chờ chút"); return }
        saveNicks()
        addLog("đăng nhập \(n.tk): mở tab mới")
        loginProcs[n.tk] = launch(["\(TREO)/dang_nhap.py", "moi", n.tk], python: "\(DIR)/.venv/bin/python") { [weak self] in self?.refresh() }
    }

    func toggleMute() {
        if muted { try? FileManager.default.removeItem(atPath: MUTE) } else { FileManager.default.createFile(atPath: MUTE, contents: nil) }
        muted.toggle()
        addLog(muted ? "tắt tiếng game" : "bật tiếng game")
    }

    // bộ tự bấm ghi âm lượng nó vừa đặt vào /tmp/sacnuoc_am_luong_PID ("0 0" = đã tắt tiếng); không có file = bản game mở trước khi có nút này
    func silent(_ pid: Int32) -> Bool {
        (try? String(contentsOfFile: "/tmp/sacnuoc_am_luong_\(pid)", encoding: .utf8))?.hasPrefix("0") ?? false
    }

    func addPair() {  // cặp mới lấy sẵn 2 tab chưa thuộc cặp nào
        let free = games.map(\.pid).filter { !pairs.joined().contains($0) }
        pairs.append([free.first ?? 0, free.dropFirst().first ?? 0])
    }

    // chạy script python, chữ nó in ra đưa vào nhật ký
    func launch(_ args: [String], _ m: Int = 0, python: String = "/usr/bin/python3", tag: String = "", done: (() -> Void)? = nil) -> Process? {  // m == 3: vào nhật ký cặp
        let p = Process()
        p.executableURL = URL(fileURLWithPath: python)
        p.arguments = args
        if let done { p.terminationHandler = { _ in DispatchQueue.main.async(execute: done) } }
        let pipe = Pipe()
        p.standardOutput = pipe
        p.standardError = pipe
        pipe.fileHandleForReading.readabilityHandler = { [weak self] h in
            let text = String(decoding: h.availableData, as: UTF8.self)
            DispatchQueue.main.async {
                text.split(whereSeparator: \.isNewline).forEach { self?.addLine(tag.isEmpty ? String($0) : "\(tag) \($0)", m) }
            }
        }
        do { try p.run(); return p } catch { addLog("không chạy được tool: \(error)", m); return nil }
    }

    func toggleRec(_ m: Int) {
        if let r = recProc, r.isRunning { r.interrupt(); return }  // dừng ghi: macro.py tự lưu rồi thoát
        let pair = m == 3, save = pair ? PAIRSAVE : AUTOSAVE
        guard pair ? !pairOn : !running else { addLog(pair ? "cặp đang phát - tắt cặp trước khi ghi" : "đang phát - tắt tool trước khi ghi", m); return }
        let pids = pair ? pairs[0] : [recPid]
        guard !pids.contains(0) else { addLog("không thấy game - mở game trước", m); return }
        guard !pair || pids[0] != pids[1] else { addLog("cặp 1: chọn tab chủ và tab phụ khác nhau", m); return }
        recProc = launch(["\(DIR)/macro.py", "rec", save, "0", "80"] + pids.map { "\($0)" }, m) { [weak self] in
            self?.recording = false
            self?.loadMacro(save, m)
            if pair { self?.applyPair() } else { self?.apply() }
        }
        recording = recProc != nil
        recMode = m
        if recording { addLog(pair ? "bấm GHI (cặp 1): tự chơi tab chủ PID \(pids[0]) và tab phụ PID \(pids[1]) (bấm vào cửa sổ để đổi tab)"
                                   : "bấm GHI: vào cửa sổ game PID \(recPid) mà tự chơi", m) }
    }

    func loadMacro(_ path: String, _ m: Int) {  // m: 2 Macro, 3 Cặp, 4 BOT 800 (file cố định, không nhớ)
        guard let d = FileManager.default.contents(atPath: path),
              let j = (try? JSONSerialization.jsonObject(with: d)) as? [String: Any],
              let ev = j["events"] as? [[Any]] else {
            macroInfo[m] = m == 3 ? "(chưa có macro cặp - chọn tab chủ, tab phụ rồi bấm GHI)" : "(chưa có macro - bấm GHI rồi tự chơi trên 1 nick)"; return
        }
        macroPath[m] = path
        if m != 4 { UserDefaults.standard.set(path, forKey: "macro\(m)") }
        let keys = ev.filter { $0.first as? String == "k" }
        let sub = keys.filter { $0.count > 6 && $0[6] as? Int == 1 }.count  // cột 7 = tab (0 chủ, 1 phụ), chỉ macro cặp có
        let len = ev.last.flatMap { $0.count > 1 ? $0[1] as? Double : nil } ?? 0
        let count = sub > 0 ? "chủ \(keys.count - sub) phím, phụ \(sub) phím" : "\(keys.count) phím" + (m == 3 ? " (macro 1 tab: phát giống nhau vào cả 2 tab)" : "")
        macroInfo[m] = "\((path as NSString).lastPathComponent): \(count), dài \(String(format: "%.1f", len)) s"
    }

    func openMacro(_ m: Int) {
        let p = NSOpenPanel()
        p.allowedContentTypes = [.json]
        p.directoryURL = URL(fileURLWithPath: DIR)
        if p.runModal() == .OK, let u = p.url { loadMacro(u.path, m); addLog("đã mở \(u.lastPathComponent)", m); m == 3 ? applyPair() : apply() }
    }

    func saveMacro(_ m: Int) {
        let p = NSSavePanel()
        p.allowedContentTypes = [.json]
        p.directoryURL = URL(fileURLWithPath: DIR)
        p.nameFieldStringValue = m == 3 ? "cap.json" : "macro.json"
        guard p.runModal() == .OK, let u = p.url else { return }
        try? FileManager.default.removeItem(at: u)
        do { try FileManager.default.copyItem(atPath: macroPath[m]!, toPath: u.path); loadMacro(u.path, m); addLog("đã lưu \(u.lastPathComponent)", m) }
        catch { addLog("không lưu được: \(error.localizedDescription)", m) }
    }

    func stopScript() {
        demGio(); dangTreo = [:]; luuVang()
        lanBat += 1
        procs.forEach { $0.terminate() }
        procs = []
        sh(["/usr/bin/pkill", "-f", SCRIPTS])
        running = false
    }

    func addLog(_ s: String, _ m: Int = 0) {
        let f = DateFormatter(); f.dateFormat = "HH:mm:ss"
        addLine("\(f.string(from: Date())) \(s)", m)
    }

    // ---- vàng cày được ----
    func tenNick(_ pid: Int32) -> String { nicks.first { nickState[$0.tk.lowercased()]?.pid == pid }?.tk ?? "tab \(pid)" }
    func batDauDem(_ ten: String, _ p: Process, _ kieu: String) {
        let k = ten.lowercased()
        dangTreo[k] = p
        // đổi kiểu treo (vd BOT 2000 -> BOT 800): tổng vàng, số trận, giờ treo tính lại từ 0 (giữ vàng hiện tại)
        if let t = vangTong[k], !t.kieu.isEmpty, t.kieu != kieu {
            addLog("[\(ten)] đổi \(t.kieu) -> \(kieu): tính vàng lại từ đầu")
            vangTong[k]?.vang = 0; vangTong[k]?.thang = 0; vangTong[k]?.giay = 0
            vangTong[k]?.vangCo = nil; vangTong[k]?.sauDoc = 0  // số vàng thật cũ: đọc lại (cặp tính tổng theo chênh lệch)
            vangPhien[k] = nil
        }
        vangTong[k, default: VangNick()].kieu = kieu
        luuVang()
        vangPhien[k, default: VangNick()].ten = ten; vangTong[k, default: VangNick()].ten = ten
    }
    func dangDem(_ k: String) -> Bool { dangTreo[k]?.isRunning ?? false }
    func demGio() {  // cộng thời gian treo cho các nick có bot đang chạy
        let now = Date(), d = now.timeIntervalSince(lanDem)
        lanDem = now
        for (k, p) in dangTreo where p.isRunning && d < 60 { vangPhien[k, default: VangNick()].giay += d; vangTong[k, default: VangNick()].giay += d }
        demLuu += 1
        if demLuu % 15 == 0 && !dangTreo.isEmpty { luuVang() }  // ~30 s lưu 1 lần
    }
    func congThang(_ ten: String, _ vang: Int) {
        let k = ten.lowercased()
        for set in [\Model.vangPhien, \Model.vangTong] {
            self[keyPath: set][k, default: VangNick()].vang += vang
            self[keyPath: set][k, default: VangNick()].thang += 1
            self[keyPath: set][k, default: VangNick()].sauDoc += vang
            if self[keyPath: set][k]?.ten.isEmpty ?? true { self[keyPath: set][k]?.ten = ten }
        }
        luuVang()
    }
    func luuVang() {
        guard let d = try? JSONEncoder().encode(vangTong) else { return }
        FileManager.default.createFile(atPath: VANG, contents: d)
    }
    func datLaiVang() { vangTong = [:]; vangPhien = [:]; luuVang(); addLog("đã đặt lại thống kê vàng") }
    func theoDoi(_ s: String) {  // đọc dòng log: trận thắng, số vàng thật
        // BOT 2000: "[nick] HH:MM:SS trận N: THẮNG ở ..."
        if s.hasPrefix("["), s.contains(": THẮNG ở "), let e = s.firstIndex(of: "]") {
            congThang(String(s[s.index(after: s.startIndex)..<e]), VANG_BOT2000)
        }
        // BOT 800 (macro.py): "HH:MM:SS PID 123: THẮNG -> THOÁT RA ..." (1 dòng mỗi trận thắng, cả khi tạo phòng hỏng)
        if let r = s.range(of: #"PID \d+: THẮNG -> THOÁT RA"#, options: .regularExpression),
           let pid = Int32(s[r].dropFirst(4).prefix { $0.isNumber }) {
            congThang(tenNick(pid), VANG_BOT800)
        }
        // Cặp 2 tab: "[nick chính] HH:MM:SS [vàng cặp] vàng: 77,774,398" (đọc trong Siêu thị mỗi 10 trận); vàng mỗi trận
        // ngẫu nhiên nên Tổng + = vàng thật tăng thêm giữa các lần đọc; "trận N: xong" đếm số trận
        if s.hasPrefix("["), let e = s.firstIndex(of: "]") {
            let ten = String(s[s.index(after: s.startIndex)..<e]), k = ten.lowercased()
            if let r = s.range(of: "[vàng cặp] vàng: "), let v = Int(s[r.upperBound...].prefix { $0.isNumber || $0 == "," }.filter(\.isNumber)) {
                if let cu = vangTong[k]?.vangCo, v > cu, v - cu < 5_000_000 {
                    for set in [\Model.vangPhien, \Model.vangTong] { self[keyPath: set][k, default: VangNick()].vang += v - cu }
                }
                let f = DateFormatter(); f.dateFormat = "HH:mm"
                vangTong[k, default: VangNick()].vangCo = v; vangTong[k, default: VangNick()].vangLuc = f.string(from: Date())
                vangTong[k, default: VangNick()].sauDoc = 0
                if vangTong[k]?.ten.isEmpty ?? true { vangTong[k]?.ten = ten }
                luuVang()
            }
            if s.range(of: #"trận \d+: xong"#, options: .regularExpression) != nil {
                vangTong[k, default: VangNick()].thang += 1; vangPhien[k, default: VangNick()].thang += 1
            }
        }
        // vàng thật: "[nick] HH:MM:SS [mua đồ] vàng: 1,234" hoặc "vàng: 1,234 → 1,000 (tiêu …)"
        if s.hasPrefix("["), let e = s.firstIndex(of: "]"), let r = s.range(of: "[mua đồ] vàng: ") {
            var t = s[r.upperBound...]
            if let a = t.range(of: "→ ") { t = t[a.upperBound...] }
            if let v = Int(t.prefix { $0.isNumber || $0 == "," }.filter(\.isNumber)) {
                let k = String(s[s.index(after: s.startIndex)..<e]).lowercased()
                let f = DateFormatter(); f.dateFormat = "HH:mm"
                vangTong[k, default: VangNick()].vangCo = v; vangTong[k, default: VangNick()].vangLuc = f.string(from: Date())
                vangTong[k, default: VangNick()].sauDoc = 0
                if vangTong[k]?.ten.isEmpty ?? true { vangTong[k]?.ten = String(s[s.index(after: s.startIndex)..<e]) }
                luuVang()
            }
        }
    }

    func addLine(_ s: String, _ m: Int) {  // m == 3: nhật ký cặp, còn lại: nhật ký chính; giữ 300 dòng cuối
        theoDoi(s)  // cả nhật ký cặp (dòng vàng của tool cặp)
        if m == 3 { pairLog.append(s); if pairLog.count > 300 { pairLog.removeFirst() } }
        else { log.append(s); if log.count > 300 { log.removeFirst() } }
    }
}

func so(_ n: Int) -> String {  // 1234567 -> "1.234.567"
    let f = NumberFormatter(); f.numberStyle = .decimal; f.groupingSeparator = "."; f.usesGroupingSeparator = true
    return f.string(from: NSNumber(value: n)) ?? "\(n)"
}
func dong(_ v: VangNick) -> String {  // "+12.000 vàng · 6 thắng · 1g05p · 11.077 vàng/giờ"
    let g = Int(v.giay) / 3600, p = Int(v.giay) % 3600 / 60
    let tb = v.giay >= 60 ? so(Int(Double(v.vang) / v.giay * 3600)) : "—"
    return "+\(so(v.vang)) vàng · \(v.thang) thắng · \(g)g\(String(format: "%02d", p))p · \(tb) vàng/giờ"
}

struct ContentView: View {
    @ObservedObject var m: Model

    var picker: some View { ForEach(m.games) { Text($0.label).tag($0.pid) } }
    @ViewBuilder var pairPicker: some View {
        Text("—").tag(Int32(0))
        ForEach(m.games) { Text($0.label).tag($0.pid) }
    }

    // ô chọn tab của cặp i (j = 0 chủ, 1 phụ); kiểm chỉ số vì xoá cặp lúc SwiftUI còn vẽ dòng cũ
    func pairSlot(_ i: Int, _ j: Int) -> Binding<Int32> {
        Binding(get: { i < m.pairs.count ? m.pairs[i][j] : 0 }, set: { if i < m.pairs.count { m.pairs[i][j] = $0 } })
    }

    // ô của nick i (kiểm chỉ số vì xoá nick lúc SwiftUI còn vẽ dòng cũ)
    func nickText(_ i: Int, _ k: WritableKeyPath<Nick, String>) -> Binding<String> {
        Binding(get: { i < m.nicks.count ? m.nicks[i][keyPath: k] : "" }, set: { if i < m.nicks.count { m.nicks[i][keyPath: k] = $0 } })
    }
    func nickPid(_ i: Int) -> Binding<Int32> {
        Binding(get: { i < m.nicks.count ? m.nicks[i].pid : 0 }, set: { if i < m.nicks.count { m.nicks[i].pid = $0 } })
    }

    func binding(_ set: ReferenceWritableKeyPath<Model, Set<Int32>>, _ pid: Int32) -> Binding<Bool> {
        Binding(get: { m[keyPath: set].contains(pid) }, set: { m.toggle(set, pid, $0) })
    }

    var body: some View {
        Form {
            Section {
                Toggle(isOn: Binding(get: { m.running }, set: { $0 ? m.turnOn() : m.turnOff() })) {
                    Text("BẬT TOOL").font(.headline)
                }
                Button(m.muted ? "🔊 Bật tiếng game" : "🔇 Tắt tiếng game") { m.toggleMute() }
                Text("Bật: chạy \(m.playMode == 5 ? "BOT 2000" : m.playMode == 4 ? "BOT 800" : "Macro") vào các bản bật \"Phát\" (theo mục BOT 2000 / BOT 800 / Macro chọn gần nhất). Tắt: dừng hết (trừ Cặp 2 tab: có công tắc BẬT CẶP riêng). Đang bật mà đổi lựa chọn / thông số thì áp dụng ngay.")
                    .font(.caption).foregroundStyle(.secondary)
            }
            Section {
                ForEach(Array(m.nicks.indices), id: \.self) { i in
                    let n = i < m.nicks.count ? m.nicks[i] : Nick()
                    let (st, color) = m.status(of: n)
                    let g = m.game(of: n)
                    VStack(alignment: .leading, spacing: 6) {
                        HStack {
                            Text("Nick \(i + 1)").font(.headline)
                            Text(st).font(.caption).foregroundStyle(color)
                            Spacer()
                            Button { m.nicks.remove(at: i) } label: { Image(systemName: "xmark.circle") }
                                .buttonStyle(.borderless).disabled(m.nicks.count == 1 || m.khoaNick).help("Xoá nick này")
                        }
                        TextField("Tài khoản", text: nickText(i, \.tk), prompt: Text("Tài khoản"))
                            .labelsHidden().textFieldStyle(.roundedBorder).disabled(m.khoaNick)
                        SecureField("Mật khẩu", text: nickText(i, \.mk), prompt: Text("Mật khẩu"))
                            .labelsHidden().textFieldStyle(.roundedBorder).disabled(m.khoaNick)
                        HStack {
                            if let g {
                                Button("Xem") { g.show() }.help("Đưa cửa sổ game của nick này lên trước")
                                if m.tab != 3 && !m.pairPids.contains(g.pid) { Toggle("Phát", isOn: binding(\.bombOn, g.pid)) }
                                if m.muted && !m.silent(g.pid) { Text("🔊 chưa tắt tiếng").font(.caption).foregroundStyle(.red) }
                            }
                            Spacer()
                            Button(g == nil ? "Đăng nhập" : "Đăng nhập lại") { m.login(i) }
                                .help("Mở tab game mới rồi tự đăng nhập nick này, vào Kênh 6")
                        }
                        // vàng cày được của nick này (đếm theo trận thắng; số vàng thật đọc lúc bật tool)
                        let k = n.tk.lowercased()
                        if let t = m.vangTong[k] {
                            HStack {
                                Text("💰 " + (t.vangCo.map { so($0 + t.sauDoc) } ?? "?") + " vàng")
                                Text("· Tổng +\(so(t.vang))" + (t.kieu.isEmpty ? "" : " (\(t.kieu))"))
                                Text("· " + (t.giay >= 60 ? so(Int(Double(t.vang) / t.giay * 3600)) : "—") + " vàng/h")
                                if m.dangDem(k) { Text("●").foregroundStyle(.green).help("đang treo") }
                            }.font(.callout)
                        }
                    }
                    .padding(.vertical, 4)
                }
                Button("＋ Thêm nick") { m.nicks.append(Nick()) }.disabled(m.khoaNick)
                let free = m.games.filter { g in !m.nicks.contains { m.game(of: $0)?.pid == g.pid } }
                if !free.isEmpty {
                    Text("Tab chưa gắn nick").font(.subheadline)
                    ForEach(free) { g in
                        HStack {
                            Text(g.label)
                            if g.cmdFile == nil { Text("(mở ngoài tool)").font(.caption).foregroundStyle(.secondary) }
                            Button("Xem") { g.show() }
                            Spacer()
                            if m.tab != 3 && !m.pairPids.contains(g.pid) { Toggle("Phát", isOn: binding(\.bombOn, g.pid)) }
                        }
                    }
                }
                Text("Đăng nhập: tool tự mở 1 tab game mới, điền tài khoản, mật khẩu, vào Kênh 6 (khoảng 4 s); các tab khác không bị đá. Phát: bật thì nick đó được treo khi BẬT TOOL. Khoá 🔒: không sửa / xoá được tài khoản, mật khẩu (tránh gõ nhầm). Tài khoản lưu ở BomberTool/treo/tai_khoan.json, chỉ trên máy này; mở lại app vẫn còn. 💰 vàng hiện tại (số thật đọc trong shop lúc bật tool + vàng thắng thêm từ đó) · Tổng + vàng cày được (trận thắng × 2.000 BOT 2000 / 800 BOT 800) · vàng/h (theo giờ bot đang đánh).")
                    .font(.caption).foregroundStyle(.secondary)
            } header: {
                HStack {
                    Text("Nick & tab game")
                    Spacer()
                    Button("Đặt lại vàng") { m.datLaiVang() }.buttonStyle(.borderless)
                        .help("Xoá thống kê vàng cày được của mọi nick (không đụng vàng trong game)")
                    Button { m.khoaNick.toggle() } label: {
                        Label(m.khoaNick ? "Đã khoá" : "Khoá", systemImage: m.khoaNick ? "lock.fill" : "lock.open")
                    }
                    .buttonStyle(.borderless).help(m.khoaNick ? "Mở khoá để sửa tài khoản / mật khẩu" : "Khoá ô tài khoản / mật khẩu")
                }
            }
            Section("Treo") {
                Picker("Kiểu treo", selection: $m.tab) {
                    Text("BOT 2000").tag(5)
                    Text("BOT 800").tag(4)
                    Text("Macro").tag(2)
                    Text("Cặp 2 tab").tag(3)
                }
                .pickerStyle(.segmented)
                .onChange(of: m.pairs) { m.applyPair() }
                .onChange(of: m.tab) { if m.tab != 3 && m.tab != m.playMode { m.playMode = m.tab; m.apply() } }
                if m.tab == 3 {
                    Toggle(isOn: Binding(get: { m.pairOn }, set: { $0 ? m.startPair() : m.turnOffPair() })) {
                        Text("BẬT CẶP").font(.headline)
                    }
                    ForEach(Array(m.pairs.indices), id: \.self) { i in
                        HStack {
                            Text("Cặp \(i + 1)").frame(width: 50, alignment: .leading)
                            Picker("chính", selection: pairSlot(i, 0)) { pairPicker }
                            Picker("phụ", selection: pairSlot(i, 1)) { pairPicker }
                            Button { m.pairs.remove(at: i) } label: { Image(systemName: "xmark.circle") }
                                .buttonStyle(.borderless).disabled(m.pairs.count == 1)
                        }.disabled(m.recording)
                    }
                    Button("＋ Thêm cặp") { m.addPair() }.disabled(m.recording)
                    Text("Map Golem truy đuổi (tool mới, nhìn màn hình, không phát lại phím ghi sẵn). Chính: nick ăn vàng (nhân vật Siêu Lucy, có pet hút vàng, ô 2 Lò xo, 3 Đinh, 5 Sâm, không để Coin hồi sinh). Phụ: nick giữ Xu giải cứu ở ô 1, là bạn của nick chính (để mời). Mỗi trận: nick chính tự sát, nick phụ ăn sâm đi lên kho, bấm Xu hồi sinh nick chính cạnh mình rồi thoát ra tạo phòng trước; nick chính nhảy lò xo vào kho, hết xu thì tự sát, gục là thoát, nhận lời mời vào phòng mới. Gặp map đặc biệt (Dark Hero…) thì thoát dựng phòng lại. Log: BomberTool/cap/log/.")
                        .font(.caption).foregroundStyle(.secondary)
                } else if m.tab == 5 {
                    DisclosureGroup("Điều kiện để treo BOT 2000") {
                        ForEach(BOT2000_DIEU_KIEN, id: \.0) { k, v in
                            LabeledContent(k) { Text(v).multilineTextAlignment(.trailing) }.font(.caption)
                        }
                    }
                    Text("Đánh máy Cực khó ở Đấu trường, map Sự kiện 2, liên tục. Mỗi trận: F5 → dồn góc rồi đứng lên lỗ đen (1,1) → chờ máy đứng trọn trong vùng nước quanh các lỗ đen → bật khiên + đinh / bóng điều khiển + Space: cả 27 lỗ đen nổ. Dính xong chờ máy hết khiên rồi đánh tiếp. Thắng thì chờ về phòng chờ; hết đồ thì bỏ trận và tự tạo lại phòng (Cực khó + Sự kiện 2).")
                        .font(.caption).foregroundStyle(.secondary)
                } else if m.tab == 4 {
                    Text(m.macroInfo[4] ?? "").font(.callout)
                    DisclosureGroup("Điều kiện để treo BOT 800") {
                        ForEach(BOT800_DIEU_KIEN, id: \.0) { k, v in
                            LabeledContent(k) { Text(v).multilineTextAlignment(.trailing) }.font(.caption)
                        }
                    }
                    Text("Đánh máy ở Đấu trường, map Đấu loại 2, liên tục. Mỗi trận: F5 → nhận spawn trên / dưới → sâm, khoan, lò xo, đinh + bóng → thấy THẮNG là THOÁT RA → tạo lại phòng (Đấu trường + thêm máy + Đấu loại 2). Tự xử lý bảng quà NHẬN KỸ NĂNG, bảng hỏi thoát trận, cú bấm bị nuốt. Cần cửa sổ game 800×632 và game mở bằng tool. Ô vật phẩm: 1 khoan, 2 lò xo, 3 đinh, 5 nhân sâm. Một vòng khoảng 7,2 s.")
                        .font(.caption).foregroundStyle(.secondary)
                } else {
                    Text(m.macroInfo[2] ?? "").font(.callout)
                    Picker("Ghi trên nick", selection: $m.recPid) { picker }.disabled(m.recording)
                    RecRow(m: m, k: 2)
                    GapRow(m: m)
                    Toggle("Nhận diện spawn trên / dưới", isOn: $m.spawnOn).onChange(of: m.spawnOn) { m.apply() }
                    Text("GHI: bấm rồi vào cửa sổ game tự chơi, xong bấm DỪNG GHI là lưu. BẬT TOOL: lặp lại macro vào các nick bật \"Phát\" (bấm BẮT ĐẦU bằng F5 có sẵn trong macro). Nhận diện spawn: macro ghi ở spawn TRÊN; mỗi lần chờ về phòng chờ, bấm F5, xem mũi tên đỏ trên đầu nhân vật mình: ở trên thì phát macro gốc, ở dưới thì phát bản đảo (S↔W, ↑↔↓).")
                        .font(.caption).foregroundStyle(.secondary)
                }
            }
            Section(m.tab == 3 ? "Nhật ký cặp" : "Nhật ký") { LogView(lines: m.tab == 3 ? m.pairLog : m.log) }
        }
        .formStyle(.grouped)
        .frame(width: 480, height: 860)
    }
}

// nút GHI / Mở / Lưu của Macro (k = 2) hoặc Cặp (k = 3); đang ghi bên này thì nút GHI bên kia khoá
struct RecRow: View {
    @ObservedObject var m: Model
    let k: Int
    var body: some View {
        let mine = m.recording && m.recMode == k
        HStack {
            Button(mine ? "■ DỪNG GHI" : "● GHI") { m.toggleRec(k) }
                .tint(mine ? .gray : .red).buttonStyle(.borderedProminent).disabled(m.recording && !mine)
            Button("Mở...") { m.openMacro(k) }.disabled(m.recording)
            Button("Lưu thành...") { m.saveMacro(k) }.disabled(m.recording)
        }
    }
}

struct GapRow: View {  // một thông số chung cho Macro và Cặp
    @ObservedObject var m: Model
    var body: some View {
        HStack {
            Text("Nghỉ giữa các lần lặp \(m.gap, specifier: "%.1f") s").frame(width: 210, alignment: .leading)
            Slider(value: $m.gap, in: 0...20, step: 0.5) { if !$0 { m.apply(); m.applyPair() } }
        }
    }
}

struct LogView: View {
    let lines: [String]
    var body: some View {
        ScrollViewReader { proxy in
            ScrollView {
                VStack(alignment: .leading, spacing: 2) {
                    ForEach(Array(lines.enumerated()), id: \.offset) { i, line in
                        Text(line).font(.system(.caption, design: .monospaced)).id(i)
                    }
                }.frame(maxWidth: .infinity, alignment: .leading).textSelection(.enabled)
            }
            .frame(height: 160)
            .onChange(of: lines.count) { _, n in proxy.scrollTo(n - 1, anchor: .bottom) }
        }
    }
}

final class AppDelegate: NSObject, NSApplicationDelegate {
    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool { true }
}

@main
struct SacNuocToolApp: App {
    @NSApplicationDelegateAdaptor(AppDelegate.self) var delegate
    @StateObject var m = Model()
    var body: some Scene {
        WindowGroup("Sặc Nước Tool") { ContentView(m: m) }
            .windowResizability(.contentSize)
    }
}
