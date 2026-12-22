// In số cửa sổ chính của một tiến trình (cửa sổ lớn nhất, bỏ mấy thanh cao 30 px): winid PID
import CoreGraphics
let pid = Int32(CommandLine.arguments[1])!
let list = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as? [[String: Any]] ?? []
let wins = list.filter { ($0[kCGWindowOwnerPID as String] as? Int32) == pid && ($0[kCGWindowLayer as String] as? Int) == 0 }
    .compactMap { w -> (Int, CGFloat)? in
        guard let b = w[kCGWindowBounds as String] as? [String: CGFloat], b["Height"]! > 30, b["Width"]! > 64 else { return nil }
        return (w[kCGWindowNumber as String] as! Int, b["Width"]! * b["Height"]!)
    }
if let best = wins.max(by: { $0.1 < $1.1 }) { print(best.0) } else { exit(1) }
