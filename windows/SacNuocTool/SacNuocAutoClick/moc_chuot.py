"""moc_chuot.py: thay dylib Mac trên Windows. Game (SDL 2.30, 32-bit) đọc vị trí chuột bằng GetCursorPos (chuột THẬT),
nên WM_MOUSEMOVE gửi ngầm bị đè. Cách sửa: thay ô GetCursorPos trong bảng import (IAT) của BoomViet.exe bằng một đoạn mã
nhỏ: cờ bật -> trả toạ độ tool đặt; cờ tắt -> gọi hàm gốc (chuột thật). Tool bật cờ chỉ trong lúc bấm.

    m = MocChuot(pid)         # cài móc (cài rồi thì dùng lại, không cài chồng)
    m.dat(sx, sy)             # GetCursorPos trong game trả (sx, sy) toạ độ màn hình
    m.tha()                   # trả lại chuột thật
Không cần trình biên dịch: viết mã máy x86 bằng tay, ghi qua WriteProcessMemory.
"""
import ctypes, struct, os
from ctypes import wintypes

k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.OpenProcess.restype = wintypes.HANDLE
k32.VirtualAllocEx.restype = ctypes.c_uint64
k32.VirtualAllocEx.argtypes = [wintypes.HANDLE, ctypes.c_uint64, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD]
k32.WriteProcessMemory.argtypes = [wintypes.HANDLE, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
k32.ReadProcessMemory.argtypes = [wintypes.HANDLE, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p]
k32.VirtualProtectEx.argtypes = [wintypes.HANDLE, ctypes.c_uint64, ctypes.c_size_t, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
k32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE

PROCESS_ALL = 0x0438  # VM_OPERATION | VM_READ | VM_WRITE | QUERY_INFORMATION
MAGIC = b"SNHK"
HAM = ("GetCursorPos",)


class MODULEENTRY32W(ctypes.Structure):
    _fields_ = [("dwSize", wintypes.DWORD), ("th32ModuleID", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                ("GlblcntUsage", wintypes.DWORD), ("ProccntUsage", wintypes.DWORD), ("modBaseAddr", ctypes.c_void_p),
                ("modBaseSize", wintypes.DWORD), ("hModule", wintypes.HMODULE), ("szModule", ctypes.c_wchar * 256),
                ("szExePath", ctypes.c_wchar * 260)]


def _module_chinh(pid):
    """(địa chỉ nạp, đường dẫn exe) của module chính tiến trình 32-bit."""
    snap = k32.CreateToolhelp32Snapshot(0x18, pid)  # SNAPMODULE | SNAPMODULE32
    if snap in (None, wintypes.HANDLE(-1).value): raise OSError("không đọc được module của game")
    try:
        me = MODULEENTRY32W(); me.dwSize = ctypes.sizeof(me)
        if not k32.Module32FirstW(snap, ctypes.byref(me)): raise OSError("Module32First lỗi")
        return me.modBaseAddr, me.szExePath
    finally:
        k32.CloseHandle(snap)


_IAT_CACHE = {}


def _iat_rva(exe):
    """RVA ô IAT của GetCursorPos trong exe (đọc bằng pefile, cache theo đường dẫn + cỡ file)."""
    key = (exe, os.path.getsize(exe))
    if key not in _IAT_CACHE:
        import pefile
        p = pefile.PE(exe, fast_load=True)
        p.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]])
        base = p.OPTIONAL_HEADER.ImageBase; rva = None
        for e in p.DIRECTORY_ENTRY_IMPORT:
            if e.dll.decode().lower() == "user32.dll":
                for i in e.imports:
                    if i.name == b"GetCursorPos": rva = i.address - base
        p.close()
        if rva is None: raise OSError("game không import GetCursorPos")
        _IAT_CACHE[key] = rva
    return _IAT_CACHE[key]


class MocChuot:
    def __init__(self, pid):
        self.pid = int(pid)
        self.h = k32.OpenProcess(PROCESS_ALL, False, self.pid)
        if not self.h: raise OSError(f"không mở được tiến trình game {pid} (lỗi {ctypes.get_last_error()}); game chạy Admin thì tool cũng phải chạy Admin")
        base, exe = _module_chinh(self.pid)
        self.iat = base + _iat_rva(exe)
        p = self._doc(self.iat, 4); p = struct.unpack("<I", p)[0]
        # đã cài từ lần chạy trước? đoạn mã nằm ở mem+32, chữ ký ở mem+16
        if p >= 32 and self._doc(p - 16, 4, im=True) == MAGIC:
            self.mem = p - 32
        else:
            self.mem = self._cai(p)

    def _doc(self, addr, n, im=False):
        b = ctypes.create_string_buffer(n); r = ctypes.c_size_t()
        if not k32.ReadProcessMemory(self.h, addr, b, n, ctypes.byref(r)):
            if im: return b""
            raise OSError(f"đọc bộ nhớ game lỗi {ctypes.get_last_error()}")
        return b.raw

    def _ghi(self, addr, data):
        r = ctypes.c_size_t()
        if not k32.WriteProcessMemory(self.h, addr, data, len(data), ctypes.byref(r)):
            raise OSError(f"ghi bộ nhớ game lỗi {ctypes.get_last_error()}")

    def _cai(self, goc):
        mem = k32.VirtualAllocEx(self.h, 0, 4096, 0x3000, 0x40)  # COMMIT|RESERVE, EXECUTE_READWRITE
        if not mem or mem > 0xFFFFFFFF: raise OSError("không cấp được bộ nhớ trong game")
        A = lambda off: struct.pack("<I", mem + off)
        code = (b"\xA1" + A(0) +              # mov eax, [cờ]
                b"\x85\xC0" +                  # test eax, eax
                b"\x74\x1D" +                  # jz goc (+29)
                b"\x8B\x44\x24\x04" +          # mov eax, [esp+4]     (lpPoint)
                b"\x8B\x0D" + A(4) +           # mov ecx, [x]
                b"\x89\x08" +                  # mov [eax], ecx
                b"\x8B\x0D" + A(8) +           # mov ecx, [y]
                b"\x89\x48\x04" +              # mov [eax+4], ecx
                b"\xB8\x01\x00\x00\x00" +      # mov eax, 1
                b"\xC2\x04\x00" +              # ret 4
                b"\xFF\x25" + A(12))           # goc: jmp [hàm gốc]
        assert code.index(b"\xFF\x25", 30) - 9 == 0x1D
        data = struct.pack("<iiiI", 0, 0, 0, goc) + MAGIC + b"\0" * 12 + code
        self._ghi(mem, data)
        cu = wintypes.DWORD()
        k32.VirtualProtectEx(self.h, self.iat, 4, 0x04, ctypes.byref(cu))
        self._ghi(self.iat, struct.pack("<I", mem + 32))
        k32.VirtualProtectEx(self.h, self.iat, 4, cu.value, ctypes.byref(cu))
        return mem

    def dat(self, sx, sy):
        self._ghi(self.mem + 4, struct.pack("<ii", int(sx), int(sy)))
        self._ghi(self.mem, struct.pack("<i", 1))

    def tha(self):
        self._ghi(self.mem, struct.pack("<i", 0))

    def go_bo(self):
        """Trả IAT về hàm gốc (không bắt buộc: cờ tắt thì móc chỉ chuyển tiếp)."""
        goc = self._doc(self.mem + 12, 4)
        cu = wintypes.DWORD()
        k32.VirtualProtectEx(self.h, self.iat, 4, 0x04, ctypes.byref(cu))
        self._ghi(self.iat, goc)
        k32.VirtualProtectEx(self.h, self.iat, 4, cu.value, ctypes.byref(cu))
