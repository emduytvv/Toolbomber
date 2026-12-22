// Gửi phím vào một tiến trình game ở nền: key PID KEYCODE GIU_MS  (GIU_MS = 0: chỉ nhả phím)
// key PID arrows 0: nhả cả 4 phím mũi tên
// key PID tap MS: nhấp nhanh cả 4 phím mũi tên (nhấn MS rồi nhả) để game chắc chắn nhận lệnh nhả
// key stream: đọc từng dòng "PID MÃ 1|0" từ stdin (1 = nhấn, 0 = nhả), gửi ngay; macro.py dùng để phát macro
// Mã phím: trái 123, phải 124, xuống 125, lên 126, A 0, S 1, D 2, W 13, Space 49
import CoreGraphics
import Foundation
let a = CommandLine.arguments
let src = CGEventSource(stateID: .privateState)
if a[1] == "stream" {
    while let line = readLine() {
        let f = line.split(separator: " ").compactMap { Int32($0) }
        guard f.count == 3 else { continue }
        CGEvent(keyboardEventSource: src, virtualKey: CGKeyCode(f[1]), keyDown: f[2] == 1)?.postToPid(f[0])
    }
    exit(0)
}
let pid = Int32(a[1])!, hold = UInt32(a[3])!
if a[2] == "arrows" {
    for k: CGKeyCode in [123, 124, 125, 126] { CGEvent(keyboardEventSource: src, virtualKey: k, keyDown: false)?.postToPid(pid) }
    exit(0)
}
if a[2] == "tap" {
    for k: CGKeyCode in [123, 124, 125, 126] {
        CGEvent(keyboardEventSource: src, virtualKey: k, keyDown: true)?.postToPid(pid)
        usleep(hold * 1000)
        CGEvent(keyboardEventSource: src, virtualKey: k, keyDown: false)?.postToPid(pid)
        usleep(20_000)
    }
    exit(0)
}
let code = CGKeyCode(a[2])!
if hold > 0 {
    CGEvent(keyboardEventSource: src, virtualKey: code, keyDown: true)?.postToPid(pid)
    usleep(hold * 1000)
}
CGEvent(keyboardEventSource: src, virtualKey: code, keyDown: false)?.postToPid(pid)
