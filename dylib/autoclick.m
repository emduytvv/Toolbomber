// Bản BomberTool (15/12/2026), chép từ ~/SacNuocAutoClick/autoclick.m, thêm CHUỘT PHẢI. Mở game: ./mo_game.sh
// Nạp vào game bằng DYLD_INSERT_LIBRARIES. Đọc file lệnh AUTOCLICK_FILE mỗi 0,05 s:
// "X Y GIAY" (X,Y tính từ góc trên-trái cửa sổ, gồm thanh tiêu đề) -> bấm trái theo nhịp; không có file -> nghỉ.
// "X Y 1lan" -> bấm trái 1 lần rồi xoá file. "X Y 1lan phai" -> bấm PHẢI 1 lần rồi xoá file (vd. kick máy trong phòng).
// "keo X1 Y1 X2 Y2" -> kéo thả: nhấn trái ở (X1,Y1), kéo dần ~0,35 s tới (X2,Y2), thả; rồi xoá file (xếp đồ vào ô).
// "di X Y" -> chỉ di chuột tới (X,Y) (không bấm) rồi xoá file: dời con trỏ của game ra khỏi bàn đấu (15/12/2026).
// "go HEX" -> đưa chuỗi (UTF-8 dạng hex) thẳng vào ô nhập chữ đang chọn của game (insertText), bỏ qua bộ gõ của
//   macOS (bộ gõ tiếng Việt Telex làm sai chữ khi gõ bằng phím ảo, thấy 15/12/2026), rồi xoá file.
// Tắt tiếng: có file "mute" cạnh file lệnh -> âm lượng game về 0 (mọi bản game cùng lúc), xoá file -> có tiếng lại.
// ĐỌC BỘ NHỚ (18/12/2026, người dùng chốt: CHỈ ĐỌC, KHÔNG GHI; Bot_auto/bo_nho/GHI_CHU.md): luồng riêng mở socket
//   /tmp/sacnuoc_bonho_<pid>.sock, mỗi lệnh 1 dòng chữ:
//   "vung"          -> các dòng "DIA_CHI_HEX CO PROT" (vùng đọc được của game), kết thúc "het"
//   "anh"           -> các dòng "DIA_CHI_HEX TRUOT_HEX TEN" (ảnh Mach-O đã nạp: game + thư viện), kết thúc "het"
//   "doc HEX N"     -> 8 byte độ dài (int64, -1 = không đọc được) rồi N byte. N <= 64 MiB.
//   KHÔNG có lệnh ghi. Đọc bằng mach_vm_read_overwrite: trang chưa cấp phát thì báo -1, không văng game.
// Build (ra file tạm rồi mv, KHÔNG ghi đè thẳng file game đang nạp):
//   clang -dynamiclib -arch arm64 -arch x86_64 -framework AppKit -framework AudioToolbox autoclick.m -o /tmp/ac.dylib && mv /tmp/ac.dylib autoclick.dylib
#import <AppKit/AppKit.h>
#import <AudioToolbox/AudioToolbox.h>
#import <objc/runtime.h>
#import <mach/mach.h>
#import <mach/mach_vm.h>
#import <mach-o/dyld.h>
#include <sys/socket.h>
#include <sys/un.h>
#include <sys/stat.h>
#include <pthread.h>

#if __has_feature(objc_arc)
#error "autoclick.m dùng retain/release bằng tay (MRC): build không có -fobjc-arc"
#endif

static volatile BOOL muted = NO;

// game (SDL) phát tiếng qua AudioQueue: chặn lúc nó nạp từng đoạn tiếng, đặt âm lượng hàng đợi theo cờ tắt tiếng
static OSStatus MuteEnqueue(AudioQueueRef q, AudioQueueBufferRef b, UInt32 n, const AudioStreamPacketDescription *d) {
    static AudioQueueRef lastQ = NULL;
    static int lastMuted = -1;
    if (q != lastQ || lastMuted != muted) {
        OSStatus r = AudioQueueSetParameter(q, kAudioQueueParam_Volume, muted ? 0.0 : 1.0);
        // ghi lại để kiểm tra: /tmp/sacnuoc_am_luong_<pid> = "âm lượng kết_quả" (kết quả 0 = đặt được)
        [[NSString stringWithFormat:@"%d %d", muted ? 0 : 1, (int)r]
            writeToFile:[NSString stringWithFormat:@"/tmp/sacnuoc_am_luong_%d", getpid()] atomically:YES encoding:NSUTF8StringEncoding error:nil];
        lastQ = q;
        lastMuted = muted;
    }
    return AudioQueueEnqueueBuffer(q, b, n, d);  // trong thư viện này gọi thẳng hàm gốc
}

__attribute__((used, section("__DATA,__interpose")))
static struct { const void *mine, *orig; } interpose[] = { { (const void *)MuteEnqueue, (const void *)AudioQueueEnqueueBuffer } };

static NSTimeInterval lastClick = 0;

static NSWindow *GameWindow(void) {
    NSWindow *best = nil;
    for (NSWindow *w in NSApp.windows)
        if (w.isVisible && (!best || w.frame.size.height > best.frame.size.height)) best = w;
    return best;
}

static void Post(NSEventType type, NSWindow *w, NSPoint p) {
    NSEvent *e = [NSEvent mouseEventWithType:type location:p modifierFlags:0
                                   timestamp:NSProcessInfo.processInfo.systemUptime
                                windowNumber:w.windowNumber context:nil eventNumber:0
                                  clickCount:(type == NSEventTypeMouseMoved ? 0 : 1)
                                    pressure:(type == NSEventTypeLeftMouseDown || type == NSEventTypeRightMouseDown ? 1.0 : 0.0)];
    if (type == NSEventTypeRightMouseDown || type == NSEventTypeRightMouseUp) {
        // mouseEventWithType tạo chuột phải với buttonNumber = 0: SDL tưởng chuột trái (thử 15/12/2026: không hiện menu).
        // Chép qua CGEvent, đặt số nút = 1 (giữ cửa sổ, toạ độ) rồi đổi lại NSEvent.
        CGEventRef c = CGEventCreateCopy(e.CGEvent);
        CGEventSetIntegerValueField(c, kCGMouseEventButtonNumber, 1);
        e = [NSEvent eventWithCGEvent:c];
        CFRelease(c);
    }
    // giao thẳng cho cửa sổ, không qua hàng đợi (qua hàng đợi bị lệch toạ độ);
    // di chuột đưa thẳng vào view vì SDL lấy vị trí bấm từ lần di chuột cuối
    // Nhấn / thả / kéo cũng đưa thẳng vào view (20/12/2026): [w sendEvent:] với LeftMouseDown làm AppKit kéo cửa sổ game
    // lên trước mọi cửa sổ khác (đo: 10-45 ms sau mỗi cú bấm), chiếm màn hình. View chuyển tiếp cho bộ nghe của SDL như thường.
    NSView *v = w.contentView;
    switch (type) {
        case NSEventTypeMouseMoved: [v mouseMoved:e]; break;
        case NSEventTypeLeftMouseDown: [v mouseDown:e]; break;
        case NSEventTypeLeftMouseUp: [v mouseUp:e]; break;
        case NSEventTypeLeftMouseDragged: [v mouseDragged:e]; break;
        case NSEventTypeRightMouseDown: [v rightMouseDown:e]; break;
        case NSEventTypeRightMouseUp: [v rightMouseUp:e]; break;
        default: [w sendEvent:e];
    }
}

// ô nhận chữ của SDL (SDLTranslatorResponder): có lúc không gắn vào cửa sổ (sau khi đăng nhập hỏng), nên bắt lấy nó mỗi
// lần SDL dùng nó nhận chữ (móc insertText:replacementRange:). Tool gõ trước 1-2 phím thật để bắt được ô.
// File này build KHÔNG có ARC (clang không -fobjc-arc) -> tự retain / release. Sửa 15/12/2026: trước đây gField không
// giữ tham chiếu; game "dựng lại ô nhận chữ" (SDL_StopTextInput bỏ ô cũ, SDL giải phóng nó) rồi lệnh "go" gửi vào ô đã
// huỷ -> game văng (SIGSEGV trong TypeText). Giờ giữ (retain) ô đang bắt, thay ô thì nhả ô cũ: ô cũ còn sống nên gửi
// vào nó không văng (insertText của SDL chỉ gọi SDL_SendKeyboardText, không phụ thuộc ô nào).
static id gField = nil;
static IMP gOrigInsert = NULL;
static void MyInsert(id self, SEL cmd, id str, NSRange r) {
    if (gField != self) {
        id old = gField;
        gField = [self retain];
        [old release];
    }
    ((void (*)(id, SEL, id, NSRange))gOrigInsert)(self, cmd, str, r);
}
// lớp SDLTranslatorResponder có thể chưa nạp lúc Init (game nạp sau) -> thử lại mỗi nhịp tới khi móc được
static void CaiMoc(void) {
    if (gOrigInsert) return;
    Class c = NSClassFromString(@"SDLTranslatorResponder");
    Method m = c ? class_getInstanceMethod(c, @selector(insertText:replacementRange:)) : NULL;
    if (m) gOrigInsert = method_setImplementation(m, (IMP)MyInsert);
    static int lanGhi = 0;
    if (gOrigInsert || lanGhi++ == 0)  // chỉ ghi lần đầu và lúc móc được (đừng ghi mỗi nhịp)
    [[NSString stringWithFormat:@"class=%d method=%d hooked=%d", c != nil, m != NULL, gOrigInsert != NULL]
        writeToFile:[NSString stringWithFormat:@"/tmp/sacnuoc_moc_%d", getpid()] atomically:YES encoding:NSUTF8StringEncoding error:nil];
}

// gõ chữ: giao chuỗi cho ô nhập của SDL (first responder hiểu NSTextInputClient) -> SDL_TEXTINPUT, không qua bộ gõ
static void TypeText(NSString *path, NSString *hex) {
    NSMutableData *d = [NSMutableData data];
    for (NSUInteger i = 0; i + 1 < hex.length; i += 2) {
        unsigned v = 0; [[NSScanner scannerWithString:[hex substringWithRange:NSMakeRange(i, 2)]] scanHexInt:&v];
        uint8_t b = (uint8_t)v; [d appendBytes:&b length:1];
    }
    NSString *s = [[[NSString alloc] initWithData:d encoding:NSUTF8StringEncoding] autorelease];
    NSWindow *w = GameWindow();
    [NSFileManager.defaultManager removeItemAtPath:path error:nil];
    if (!s || !w) return;
    // ô nhận chữ của SDL: SDLTranslatorResponder (con của contentView, hiểu NSTextInputClient). firstResponder có thể là
    // chính cửa sổ / SDLView (không nhận insertText). Thứ tự (15/12/2026): ô đang sống trước (firstResponder, rồi ô đang
    // gắn trong cây view của cửa sổ), cuối cùng mới tới gField (ô bắt được lần nhận chữ cuối, đã retain nên luôn còn
    // sống, kể cả khi không gắn vào cửa sổ: tab nằm sau chưa từng giữ bàn phím).
    id r = w.firstResponder;
    NSString *nguon = @"first";
    if (![r conformsToProtocol:@protocol(NSTextInputClient)]) {
        r = nil;
        NSMutableArray *q = [NSMutableArray arrayWithObject:w.contentView];
        while (q.count) {
            NSView *v = q[0]; [q removeObjectAtIndex:0];
            if ([v conformsToProtocol:@protocol(NSTextInputClient)]) { r = v; nguon = @"cay_view"; break; }
            [q addObjectsFromArray:v.subviews];
        }
    }
    if (!r) {  // SDL trả ô nhận chữ qua windowWillReturnFieldEditor: (không nằm trong cây view): hỏi cửa sổ, KHÔNG tạo mới
        id fe = [w fieldEditor:NO forObject:nil];
        if ([fe isKindOfClass:NSClassFromString(@"SDLTranslatorResponder")]) { r = fe; nguon = @"field_editor"; }
    }
    if (!r && gField) { r = gField; nguon = [gField superview] ? @"gField" : @"gField_khong_gan"; }
    if (!r) nguon = @"khong_co_o";
    NSString *dbg = [NSString stringWithFormat:@"first=%@ dung=%@ textinput=%d nguon=%@",
                     NSStringFromClass([w.firstResponder class]), NSStringFromClass([r class]),
                     [r conformsToProtocol:@protocol(NSTextInputClient)], nguon];
    [dbg writeToFile:[NSString stringWithFormat:@"/tmp/sacnuoc_go_%d", getpid()] atomically:YES encoding:NSUTF8StringEncoding error:nil];
    if ([r respondsToSelector:@selector(unmarkText)]) [r unmarkText];  // chữ bộ gõ đang soạn dở
    if ([r respondsToSelector:@selector(insertText:replacementRange:)])
        [r insertText:s replacementRange:NSMakeRange(NSNotFound, 0)];
}

// kéo thả bằng chuột trái: Down ở p1 -> 12 lần Dragged đều tới p2 (mỗi 30 ms) -> Up ở p2. Gửi thẳng cho cửa sổ như bấm.
static BOOL dragging = NO;
static void Drag(NSString *path, NSArray *a) {
    if (dragging) return;
    NSWindow *w = GameWindow();
    if (!w || w.isMiniaturized) return;
    [NSFileManager.defaultManager removeItemAtPath:path error:nil];
    dragging = YES;
    CGFloat h = w.frame.size.height;
    NSPoint p1 = NSMakePoint([a[1] doubleValue], h - [a[2] doubleValue]), p2 = NSMakePoint([a[3] doubleValue], h - [a[4] doubleValue]);
    Post(NSEventTypeMouseMoved, w, p1);
    Post(NSEventTypeLeftMouseDown, w, p1);
    int n = 12;
    for (int k = 1; k <= n; k++) {
        NSPoint p = NSMakePoint(p1.x + (p2.x - p1.x) * k / n, p1.y + (p2.y - p1.y) * k / n);
        dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)(60 + 30 * k) * NSEC_PER_MSEC), dispatch_get_main_queue(), ^{
            Post(NSEventTypeLeftMouseDragged, w, p); });
    }
    dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)(60 + 30 * n + 80) * NSEC_PER_MSEC), dispatch_get_main_queue(), ^{
        Post(NSEventTypeLeftMouseUp, w, p2); dragging = NO; });
}

static void Tick(void) {
    CaiMoc();
    NSString *path = NSProcessInfo.processInfo.environment[@"AUTOCLICK_FILE"];
    if (path) muted = [NSFileManager.defaultManager fileExistsAtPath:
                       [path.stringByDeletingLastPathComponent stringByAppendingPathComponent:@"mute"]];
    NSString *cmd = path ? [NSString stringWithContentsOfFile:path encoding:NSUTF8StringEncoding error:nil] : nil;
    if (!cmd) return;
    NSArray *a = [[cmd stringByTrimmingCharactersInSet:NSCharacterSet.whitespaceAndNewlineCharacterSet]
                  componentsSeparatedByCharactersInSet:NSCharacterSet.whitespaceCharacterSet];
    if (a.count == 2 && [a[0] isEqualToString:@"go"]) { TypeText(path, a[1]); return; }
    if (a.count == 5 && [a[0] isEqualToString:@"keo"]) { Drag(path, a); return; }
    if (a.count == 3 && [a[0] isEqualToString:@"di"]) {
        // chỉ di chuột: con trỏ game (SDL vẽ ở chỗ di chuột cuối) đứng ở cú bấm cuối, có lúc che mũi tên trên đầu nhân vật
        NSWindow *w = GameWindow();
        if (!w || w.isMiniaturized) return;
        [NSFileManager.defaultManager removeItemAtPath:path error:nil];
        Post(NSEventTypeMouseMoved, w, NSMakePoint([a[1] doubleValue], w.frame.size.height - [a[2] doubleValue]));
        return;
    }
    if (a.count < 2) return;
    // "X Y 1lan": bấm đúng 1 lần rồi tự xoá file (game đứng hình thì lệnh nằm chờ, không mất);
    // "X Y GIAY": bấm lặp, cách nhau ít nhất GIAY giây (như cũ)
    BOOL once = a.count > 2 && [a[2] isEqualToString:@"1lan"];
    double gap = once ? 0.1 : a.count > 2 ? [a[2] doubleValue] : 1.0;
    NSTimeInterval now = NSProcessInfo.processInfo.systemUptime;
    if (now - lastClick < gap) return;
    NSWindow *w = GameWindow();
    if (!w || w.isMiniaturized) return;
    if (once) [NSFileManager.defaultManager removeItemAtPath:path error:nil];
    lastClick = now;
    // toạ độ cửa sổ của AppKit gốc ở dưới-trái
    NSPoint p = NSMakePoint([a[0] doubleValue], w.frame.size.height - [a[1] doubleValue]);
    BOOL right = once && a.count > 3 && [a[3] isEqualToString:@"phai"];
    Post(NSEventTypeMouseMoved, w, p);
    Post(right ? NSEventTypeRightMouseDown : NSEventTypeLeftMouseDown, w, p);
    dispatch_after(dispatch_time(DISPATCH_TIME_NOW, 60 * NSEC_PER_MSEC), dispatch_get_main_queue(), ^{
        Post(right ? NSEventTypeRightMouseUp : NSEventTypeLeftMouseUp, w, p); });
}

// ---- đọc bộ nhớ (chỉ đọc) ----
static int GuiHet(int fd, const void *p, size_t n) {
    const char *c = p;
    while (n) { ssize_t k = write(fd, c, n); if (k <= 0) return -1; c += k; n -= (size_t)k; }
    return 0;
}
static int GuiChu(int fd, const char *s) { return GuiHet(fd, s, strlen(s)); }

static void LenhVung(int fd) {
    mach_vm_address_t a = 0; mach_vm_size_t n = 0; char dong[128];
    for (;;) {
        vm_region_basic_info_data_64_t info; mach_msg_type_number_t cnt = VM_REGION_BASIC_INFO_COUNT_64; mach_port_t obj;
        if (mach_vm_region(mach_task_self(), &a, &n, VM_REGION_BASIC_INFO_64, (vm_region_info_t)&info, &cnt, &obj) != KERN_SUCCESS) break;
        if (info.protection & VM_PROT_READ) {
            snprintf(dong, sizeof dong, "%llx %llu %d\n", (unsigned long long)a, (unsigned long long)n, info.protection);
            if (GuiChu(fd, dong)) return;
        }
        a += n;
    }
    GuiChu(fd, "het\n");
}

static void LenhAnh(int fd) {
    char dong[1200];
    for (uint32_t i = 0; i < _dyld_image_count(); i++) {
        snprintf(dong, sizeof dong, "%llx %llx %s\n", (unsigned long long)(uintptr_t)_dyld_get_image_header(i),
                 (unsigned long long)_dyld_get_image_vmaddr_slide(i), _dyld_get_image_name(i));
        if (GuiChu(fd, dong)) return;
    }
    GuiChu(fd, "het\n");
}

static void LenhDoc(int fd, unsigned long long a, long long n) {
    static char *buf = NULL;
    if (!buf) buf = malloc(64 << 20);
    int64_t kq = -1;
    if (n > 0 && n <= (64 << 20)) {
        mach_vm_size_t got = 0;
        if (mach_vm_read_overwrite(mach_task_self(), a, (mach_vm_size_t)n, (mach_vm_address_t)(uintptr_t)buf, &got) == KERN_SUCCESS)
            kq = (int64_t)got;
    }
    if (GuiHet(fd, &kq, 8)) return;
    if (kq > 0) GuiHet(fd, buf, (size_t)kq);
}

static void PhucVu(int fd) {
    char dong[256]; size_t k = 0;
    for (;;) {
        char ch; if (read(fd, &ch, 1) != 1) return;
        if (ch != '\n') { if (k + 1 < sizeof dong) dong[k++] = ch; continue; }
        dong[k] = 0; k = 0;
        unsigned long long a; long long n;
        if (!strcmp(dong, "vung")) LenhVung(fd);
        else if (!strcmp(dong, "anh")) LenhAnh(fd);
        else if (sscanf(dong, "doc %llx %lld", &a, &n) == 2) LenhDoc(fd, a, n);
        else { int64_t loi = -2; GuiHet(fd, &loi, 8); }
    }
}

static void *MayChuBoNho(void *_) {
    char path[104]; snprintf(path, sizeof path, "/tmp/sacnuoc_bonho_%d.sock", getpid());
    unlink(path);
    int s = socket(AF_UNIX, SOCK_STREAM, 0);
    struct sockaddr_un ad; memset(&ad, 0, sizeof ad); ad.sun_family = AF_UNIX;
    strncpy(ad.sun_path, path, sizeof ad.sun_path - 1);
    if (s < 0 || bind(s, (struct sockaddr *)&ad, sizeof ad) || listen(s, 4)) return NULL;
    chmod(path, 0600);
    for (;;) {
        int c = accept(s, NULL, NULL);
        if (c < 0) continue;
        int mot = 1; setsockopt(c, SOL_SOCKET, SO_NOSIGPIPE, &mot, sizeof mot);  // khách ngắt giữa chừng: không văng game
        PhucVu(c);  // 1 khách mỗi lúc (đủ cho tool)
        close(c);
    }
    return NULL;
}

__attribute__((constructor)) static void Init(void) {
    pthread_t th; pthread_create(&th, NULL, MayChuBoNho, NULL); pthread_detach(th);
    dispatch_async(dispatch_get_main_queue(), ^{
        // báo cho tool biết bản dylib này hiểu lệnh "1lan" (và "1lan phai" = chuột phải); "bonho" = có socket đọc bộ nhớ
        [@"1lan phai go keo di bonho" writeToFile:[NSString stringWithFormat:@"/tmp/sacnuoc_autoclick_%d", getpid()]
                  atomically:YES encoding:NSUTF8StringEncoding error:nil];
        CaiMoc();
        NSTimer *t = [NSTimer timerWithTimeInterval:0.05 repeats:YES block:^(NSTimer *_) { Tick(); }];
        [NSRunLoop.mainRunLoop addTimer:t forMode:NSRunLoopCommonModes];
    });
}
