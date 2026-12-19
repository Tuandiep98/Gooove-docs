"""Everything the Gooove docs site says, in Vietnamese and English.

Facts here follow the app's code (Gooove repo): what is collected, where it
goes, how long it is kept. Change them together with the app.
"""

EMAIL = "tuandiep98usa@gmail.com"
OPERATOR = {"vi": "Tuấn Điệp", "en": "Tuấn Điệp"}
EFFECTIVE = {"vi": "19/12/2026", "en": "19 December 2026"}
VERSION = "1.0"

UI = {
    "vi": {
        "skip": "Bỏ qua tới nội dung",
        "nav_label": "Trang",
        "footer_label": "Liên kết",
        "switch": "English",
        "tagline": "Biết lúc nào nên đi, trước khi kẹt xe.",
        "nav": {
            "home": "Trang chủ",
            "privacy": "Quyền riêng tư",
            "terms": "Điều khoản",
            "support": "Hỗ trợ",
            "account-deletion": "Xoá tài khoản",
        },
    },
    "en": {
        "skip": "Skip to content",
        "nav_label": "Pages",
        "footer_label": "Links",
        "switch": "Tiếng Việt",
        "tagline": "Know when to leave, before the traffic.",
        "nav": {
            "home": "Home",
            "privacy": "Privacy",
            "terms": "Terms",
            "support": "Support",
            "account-deletion": "Delete account",
        },
    },
}


def meta(lang: str) -> str:
    if lang == "vi":
        return f'<p class="meta">Phiên bản {VERSION} · Có hiệu lực từ {EFFECTIVE["vi"]}</p>'
    return f'<p class="meta">Version {VERSION} · Effective {EFFECTIVE["en"]}</p>'


def toc(title: str, items: list[tuple[str, str]]) -> str:
    links = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in items)
    return f'<nav class="toc" aria-label="{title}"><p>{title}</p><ol>{links}</ol></nav>'


def sections(items: list[tuple[str, str, str]]) -> str:
    return "".join(
        f'<section id="{a}"><h2>{i}. {t}</h2>{body}</section>'
        for i, (a, t, body) in enumerate(items, start=1)
    )


def doc(eyebrow: str, title: str, lead: str, lang: str, toc_title: str, items) -> str:
    return (
        f'<main id="main"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1>'
        f'{meta(lang)}<p class="lead">{lead}</p>'
        f"{toc(toc_title, [(a, t) for a, t, _ in items])}{sections(items)}</main>"
    )


ICONS = {
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "bell": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8a6 6 0 0 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "route": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/></svg>',
    "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>',
    "family": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
    "chart": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18"/><path d="M7 16V11M12 16V7M17 16v-3"/></svg>',
    "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
}


# --------------------------------------------------------------------------
# Home
# --------------------------------------------------------------------------

def home(lang: str):
    vi = lang == "vi"
    cards = [
        ("clock", "Giờ đi theo kẹt xe thực tế", "Kiểm tra giao thông trên chính tuyến bạn đi, cộng tốc độ của riêng bạn và thời tiết, rồi gợi ý một giờ đi.") if vi else
        ("clock", "A time to leave, from live traffic", "Checks traffic on your own route, adds your own pace and the weather, then gives you one time to leave."),
        ("bell", "Chỉ báo khi có chuyện", "Ngày thông thoáng thì im lặng. Kẹt xe, đường đóng hay mưa to mới có một thông báo ngắn.") if vi else
        ("bell", "Only speaks up when it matters", "A clear day stays quiet. Traffic, a closure or heavy rain gets one short notification."),
        ("route", "Tự học con đường bạn đi", "Sau vài chuyến, Gooove biết bạn đi đường nào và mất bao lâu, rồi chỉ còn ghi lúc đi và lúc đến.") if vi else
        ("route", "Learns the road you take", "After a few trips Gooove knows your route and how long it takes, then only notes when you leave and arrive."),
        ("wrench", "Xe luôn sẵn sàng", "Nhắc bảo dưỡng theo quãng đường thật, ước tính xăng còn đi được bao xa với giá xăng mới nhất.") if vi else
        ("wrench", "Your vehicle, always ready", "Maintenance reminders from the distance you actually ride, and how far your tank will go at today's price."),
        ("family", "Cả nhà biết bạn đã đến", "Người thân biết khi bạn rời nhà hay đã đến nơi, ở mức chia sẻ do chính bạn chọn.") if vi else
        ("family", "Family knows you got there", "Loved ones see when you leave or arrive, at the sharing level you choose."),
        ("chart", "Tổng kết mỗi tuần", "Đúng giờ bao nhiêu lần, mất bao lâu trên đường, chạy bao nhiêu km và tốn bao nhiêu xăng.") if vi else
        ("chart", "A recap every week", "How often you were on time, time on the road, distance and what the fuel cost."),
    ]
    card_html = "".join(
        f'<article class="card">{ICONS[i]}<h3>{t}</h3><p>{d}</p></article>' for i, t, d in cards
    )

    def body(up):
        shot = up(f"assets/home-{lang}.webp")
        if vi:
            hero = (
                '<p class="eyebrow">Gooove cho iPhone và Android</p>'
                "<h1>Biết lúc nào nên đi, trước khi kẹt xe</h1>"
                '<p class="lead">Khai báo Nhà, Nơi làm việc và giờ cần đến. Gooove theo dõi kẹt xe trên đúng con đường bạn đi và báo giờ nên rời nhà.</p>'
                f'<div class="cta"><a class="button" href="{up("support/")}">Hướng dẫn và hỗ trợ</a>'
                f'<a class="button quiet" href="{up("privacy/")}">Quyền riêng tư</a></div>'
            )
            alt = "Màn hình chính của Gooove: bản đồ tuyến đi làm và giờ nên đi 07:42"
        else:
            hero = (
                '<p class="eyebrow">Gooove for iPhone and Android</p>'
                "<h1>Know when to leave, before the traffic</h1>"
                '<p class="lead">Set your Home, your Work and when you need to be there. Gooove watches traffic on the road you actually take and tells you when to leave.</p>'
                f'<div class="cta"><a class="button" href="{up("en/support/")}">Help and support</a>'
                f'<a class="button quiet" href="{up("en/privacy/")}">Privacy</a></div>'
            )
            alt = "Gooove's home screen: the commute on a map and a 07:42 time to leave"
        return (
            f'<main id="main" class="wide"><section class="hero"><div>{hero}</div>'
            f'<div class="shot"><img src="{shot}" alt="{alt}" width="440" height="956"></div></section>'
            f'<section class="features" aria-label="{"Tính năng" if vi else "Features"}">{card_html}</section></main>'
        )

    return {
        "title": "Gooove — Biết lúc nào nên đi, trước khi kẹt xe" if vi else "Gooove — Know when to leave, before the traffic",
        "description": "Gooove báo giờ nên rời nhà theo kẹt xe thực tế, tự học đường đi và nhắc bảo dưỡng xe." if vi else
        "Gooove tells you when to leave from live traffic, learns your route and minds your vehicle.",
        "body": body,
    }


# --------------------------------------------------------------------------
# Privacy policy
# --------------------------------------------------------------------------

def privacy(lang: str):
    if lang == "vi":
        items = [
            ("controller", "Ai chịu trách nhiệm và phạm vi", f"""
<p>Ứng dụng Gooove (iOS và Android) do <strong>{OPERATOR['vi']}</strong>, nhà phát triển cá nhân, phát triển và vận hành ("chúng tôi"). Chúng tôi là bên kiểm soát dữ liệu cá nhân được nêu trong chính sách này.</p>
<p>Chính sách áp dụng cho ứng dụng Gooove, các dịch vụ máy chủ của nó và trang web này. Liên hệ về quyền riêng tư: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<div class="note"><p><strong>Tóm tắt:</strong> Gooove cần vị trí của bạn để biết lúc bạn rời nhà và đến nơi; đó là cốt lõi của ứng dụng. Chúng tôi không bán dữ liệu, không hiển thị quảng cáo, không theo dõi bạn qua các ứng dụng khác. Bạn có thể xoá toàn bộ dữ liệu bất cứ lúc nào trong Cài đặt.</p></div>
"""),
            ("data", "Dữ liệu chúng tôi xử lý", """
<div class="table-wrap"><table>
<thead><tr><th>Loại dữ liệu</th><th>Ví dụ</th><th>Khi nào</th></tr></thead>
<tbody>
<tr><td>Tài khoản</td><td>Mã tài khoản ẩn danh tạo khi mở app lần đầu. Nếu bạn liên kết Apple hoặc Google: email và tên do nhà cung cấp gửi. Tên hiển thị trong gia đình.</td><td>Luôn có mã ẩn danh; email/tên chỉ khi bạn đăng nhập Apple/Google</td></tr>
<tr><td>Địa điểm của bạn</td><td>Toạ độ và tên Nhà, Nơi làm việc, các địa điểm bạn lưu, tiệm sửa xe bạn thêm</td><td>Khi bạn khai báo</td></tr>
<tr><td>Vị trí</td><td>Thời điểm ra/vào vùng quanh địa điểm (geofence); đường đi GPS của các chuyến đầu để học tuyến; vết di chuyển của chuyến ngoài lịch, chạy bộ và đi bộ; vị trí điểm dừng (ví dụ cây xăng)</td><td>Khi bạn cấp quyền vị trí, kể cả khi app chạy nền</td></tr>
<tr><td>Hoạt động thể chất</td><td>Loại di chuyển của chuyến (xe, xe đạp, đi bộ, chạy), số bước, quãng đường đo bằng máy đếm bước</td><td>Khi bạn cấp quyền Chuyển động &amp; thể chất / Hoạt động thể chất</td></tr>
<tr><td>Chuyến đi</td><td>Giờ đi, giờ đến, quãng đường, tuyến đã khớp bản đồ, đúng giờ hay trễ, thời tiết lúc đi</td><td>Mỗi chuyến</td></tr>
<tr><td>Xe</td><td>Tên và mẫu xe, số km đồng hồ, lần đổ xăng (số tiền, số lít), bảo dưỡng và chi phí bạn nhập</td><td>Khi bạn nhập hoặc xác nhận</td></tr>
<tr><td>Gia đình</td><td>Thành viên, mức chia sẻ, sự kiện rời/đến địa điểm, nhật ký ai đã xem dữ liệu của bạn</td><td>Chỉ khi bạn tham gia một gia đình</td></tr>
<tr><td>Thiết bị</td><td>Mã nhận thông báo đẩy, mã Live Activity (iOS), ngôn ngữ, hệ điều hành</td><td>Khi bạn cho phép thông báo</td></tr>
<tr><td>Chẩn đoán và sử dụng</td><td>Nhật ký kỹ thuật của quá trình ghi chuyến; khoảng mười sự kiện sử dụng ẩn danh qua Firebase Analytics (ví dụ hoàn tất cài đặt, chấp nhận gợi ý tuyến)</td><td>Khi dùng app</td></tr>
</tbody></table></div>
<p><strong>Chúng tôi không thu thập:</strong> danh bạ, ảnh, micro, nội dung tin nhắn, thông tin thanh toán, mã quảng cáo cho mục đích quảng cáo.</p>
"""),
            ("use", "Chúng tôi dùng dữ liệu để làm gì", """
<ul>
<li><strong>Tính giờ đi:</strong> lấy tình trạng giao thông và thời tiết trên tuyến của bạn, kết hợp với thời gian đi thực tế của bạn để gợi ý giờ rời nhà.</li>
<li><strong>Ghi lại chuyến đi:</strong> nhận biết lúc bạn rời một địa điểm và đến địa điểm khác, kể cả khi app đã đóng, để cập nhật Live Activity, widget, thông báo chuyến đi và lịch sử.</li>
<li><strong>Học tuyến đường:</strong> khớp vết GPS của vài chuyến đầu với bản đồ để tìm con đường bạn thực sự đi.</li>
<li><strong>Thông báo:</strong> gửi cảnh báo kẹt xe, thời tiết, nhắc bảo dưỡng, xăng sắp hết, tổng kết tuần, câu hỏi xác nhận chuyến.</li>
<li><strong>Xe:</strong> cộng quãng đường cho từng xe để tính hạn bảo dưỡng và lượng xăng còn lại.</li>
<li><strong>Gia đình:</strong> cho người thân biết bạn đã rời hay đến nơi, theo đúng mức bạn chọn chia sẻ.</li>
<li><strong>Cải thiện độ tin cậy:</strong> nhật ký chẩn đoán và sự kiện sử dụng ẩn danh giúp chúng tôi sửa lỗi ghi chuyến và hiểu tính năng nào hữu ích.</li>
</ul>
<p>Cơ sở xử lý: sự đồng ý của bạn (bạn cấp quyền vị trí, chuyển động, thông báo và có thể thu hồi bất cứ lúc nào trong cài đặt của máy) và việc cung cấp dịch vụ bạn yêu cầu.</p>
<p><strong>Dữ liệu gộp:</strong> một số con số được gộp từ nhiều người dùng mà không gắn với ai, ví dụ thời gian đi trung bình của một loại xe, hoặc vị trí một cây xăng mà nhiều người đã xác nhận đổ xăng ở đó. Những dữ liệu gộp này không cho phép nhận ra bạn.</p>
<p>Chúng tôi <strong>không bán</strong> dữ liệu cá nhân, không dùng để quảng cáo và không lập hồ sơ để quảng cáo.</p>
"""),
            ("sharing", "Bên xử lý và chia sẻ dữ liệu", """
<p>Gooove dùng các nhà cung cấp sau để vận hành. Họ chỉ nhận phần dữ liệu cần cho việc của mình và xử lý theo chỉ dẫn của chúng tôi:</p>
<div class="table-wrap"><table>
<thead><tr><th>Nhà cung cấp</th><th>Mục đích</th><th>Dữ liệu nhận</th></tr></thead>
<tbody>
<tr><td>Supabase</td><td>Máy chủ, cơ sở dữ liệu, đăng nhập</td><td>Toàn bộ dữ liệu tài khoản nêu trên</td></tr>
<tr><td>Google Firebase</td><td>Gửi thông báo đẩy (Android, iOS); thống kê sử dụng ẩn danh</td><td>Mã thiết bị nhận thông báo, nội dung thông báo; sự kiện sử dụng</td></tr>
<tr><td>Apple</td><td>Thông báo đẩy và Live Activity trên iOS; Đăng nhập với Apple; dữ liệu thời tiết (Apple Weather)</td><td>Mã thông báo, nội dung hiển thị; toạ độ điểm cần xem thời tiết</td></tr>
<tr><td>Google</td><td>Đăng nhập với Google</td><td>Thông tin đăng nhập do bạn đồng ý chia sẻ</td></tr>
<tr><td>Mapbox</td><td>Bản đồ, tìm địa chỉ, chỉ đường, khớp vết GPS với đường</td><td>Toạ độ địa điểm và tuyến, vết GPS cần khớp</td></tr>
<tr><td>VIETMAP</td><td>Tuyến đường và tình trạng giao thông tại Việt Nam</td><td>Toạ độ điểm đầu, điểm cuối và điểm trên tuyến</td></tr>
<tr><td>OpenWeatherMap</td><td>Thời tiết dọc tuyến</td><td>Toạ độ các điểm trên tuyến</td></tr>
<tr><td>DeepSeek</td><td>Nhận diện mẫu xe khi bạn bấm "Nhận diện mẫu xe"</td><td>Chỉ tên xe bạn gõ, không kèm thông tin khác</td></tr>
</tbody></table></div>
<p>Giá xăng được đọc từ trang công khai của Petrolimex; dữ liệu cây xăng và tiệm sửa xe lấy từ OpenStreetMap và Overture Maps. Không dữ liệu nào của bạn được gửi tới các nguồn này.</p>
<p><strong>Gia đình:</strong> nếu bạn tham gia một gia đình, các thành viên thấy dữ liệu theo mức bạn chọn cho từng người: Cơ bản (rời/đến địa điểm đã lưu, chuyến đang đi) hoặc Nâng cao (thêm các điểm dừng trong 7 ngày và xe). Bạn đổi hoặc tạm dừng bất cứ lúc nào.</p>
<p>Chúng tôi có thể tiết lộ dữ liệu khi pháp luật bắt buộc hoặc theo yêu cầu hợp lệ của cơ quan nhà nước có thẩm quyền.</p>
"""),
            ("retention", "Lưu trữ, bảo mật và thời hạn lưu giữ", """
<ul>
<li><strong>Trên máy:</strong> dữ liệu chờ gửi được lưu trong cơ sở dữ liệu mã hoá; khoá nằm trong Keychain (iOS) hoặc Keystore (Android). Dữ liệu này không được sao lưu lên iCloud hay Google và không chuyển sang máy khác.</li>
<li><strong>Khi truyền:</strong> mọi kết nối tới máy chủ đều qua HTTPS.</li>
<li><strong>Trên máy chủ:</strong> mỗi tài khoản chỉ đọc được dữ liệu của chính mình (phân quyền theo từng dòng dữ liệu). Máy chủ có thể đặt ngoài Việt Nam; khi đó dữ liệu được chuyển ra nước ngoài với cùng mức bảo vệ nêu trong chính sách này.</li>
</ul>
<h3>Thời hạn lưu giữ</h3>
<div class="table-wrap"><table>
<thead><tr><th>Dữ liệu</th><th>Thời hạn</th></tr></thead>
<tbody>
<tr><td>Điểm GPS thô của chuyến trên máy</td><td>Xoá ngay khi đã gửi lên máy chủ thành công</td></tr>
<tr><td>Vết di chuyển chi tiết trên máy chủ</td><td>7 ngày, sau đó chỉ giữ quãng đường và tuyến đã tính</td></tr>
<tr><td>Sự kiện rời/đến của gia đình, nhật ký ai đã xem, thông báo gia đình đã gửi</td><td>7 ngày</td></tr>
<tr><td>Tài khoản ẩn danh không còn được dùng (ví dụ đã gỡ app)</td><td>Tự động xoá sau khoảng 30 ngày không hoạt động</td></tr>
<tr><td>Mọi dữ liệu khác của tài khoản</td><td>Đến khi bạn xoá tài khoản</td></tr>
</tbody></table></div>
"""),
            ("rights", "Quyền và lựa chọn của bạn", f"""
<p>Theo pháp luật Việt Nam về bảo vệ dữ liệu cá nhân (và GDPR nếu bạn ở Liên minh châu Âu), bạn có quyền:</p>
<ul>
<li>biết và truy cập dữ liệu của mình; phần lớn hiển thị ngay trong app (chuyến đi, xe, địa điểm, gia đình);</li>
<li>chỉnh sửa: đổi địa điểm, lịch đi, xe, sửa xe của từng chuyến;</li>
<li>rút lại sự đồng ý: tắt quyền vị trí, chuyển động hoặc thông báo trong cài đặt của máy; tắt từng loại thông báo trong Cài đặt của Gooove;</li>
<li>xoá dữ liệu: <strong>Cài đặt → Xoá toàn bộ dữ liệu</strong> xoá ngay tài khoản và mọi dữ liệu trên máy chủ (xem <a href="../account-deletion/">Xoá tài khoản</a>);</li>
<li>yêu cầu bản sao dữ liệu, phản đối hoặc hạn chế xử lý, và khiếu nại với cơ quan bảo vệ dữ liệu.</li>
</ul>
<p>Gửi yêu cầu tới <a href="mailto:{EMAIL}">{EMAIL}</a>. Chúng tôi trả lời trong vòng 30 ngày.</p>
"""),
            ("children", "Trẻ em", """
<p>Gooove không dành cho trẻ em dưới 13 tuổi và chúng tôi không cố ý thu thập dữ liệu của trẻ em dưới 13 tuổi. Nếu bạn cho rằng một trẻ em đã dùng Gooove, hãy liên hệ để chúng tôi xoá dữ liệu.</p>
"""),
            ("changes", "Thay đổi chính sách", """
<p>Khi chính sách thay đổi, chúng tôi cập nhật trang này cùng ngày hiệu lực mới. Với thay đổi quan trọng (ví dụ thêm loại dữ liệu hoặc bên nhận mới), chúng tôi sẽ báo trong app trước khi áp dụng.</p>
"""),
            ("contact", "Liên hệ", f"""
<p>{OPERATOR['vi']} — email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""),
        ]
        return {
            "title": "Chính sách quyền riêng tư — Gooove",
            "description": "Gooove thu thập dữ liệu gì, dùng để làm gì, chia sẻ với ai, lưu bao lâu và cách bạn xoá.",
            "body": lambda up: doc("Pháp lý", "Chính sách quyền riêng tư", "Chính sách này giải thích Gooove xử lý dữ liệu cá nhân của bạn như thế nào.", "vi", "Nội dung", items),
        }

    items = [
        ("controller", "Who we are and scope", f"""
<p>The Gooove app (iOS and Android) is developed and operated by <strong>{OPERATOR['en']}</strong>, an independent developer ("we"). We are the controller of the personal data described in this policy.</p>
<p>This policy covers the Gooove app, its backend services and this website. Privacy contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<div class="note"><p><strong>In short:</strong> Gooove needs your location to know when you leave and arrive; that is the core of the app. We do not sell data, show ads or track you across other apps. You can delete all your data at any time in Settings.</p></div>
"""),
        ("data", "Data we process", """
<div class="table-wrap"><table>
<thead><tr><th>Category</th><th>Examples</th><th>When</th></tr></thead>
<tbody>
<tr><td>Account</td><td>An anonymous account ID created on first launch. If you link Apple or Google: the email and name the provider sends. Your display name in a family.</td><td>Anonymous ID always; email/name only if you sign in with Apple/Google</td></tr>
<tr><td>Your places</td><td>Coordinates and names of Home, Work, saved places and garages you add</td><td>When you enter them</td></tr>
<tr><td>Location</td><td>When you cross the area around a place (geofences); GPS traces of the first trips to learn your route; traces of trips outside your routines, runs and walks; where you stopped (e.g. at a fuel station)</td><td>When you grant location access, including in the background</td></tr>
<tr><td>Physical activity</td><td>How a trip was made (vehicle, bicycle, walking, running), steps, pedometer distance</td><td>When you grant Motion &amp; Fitness / Physical activity access</td></tr>
<tr><td>Trips</td><td>Departure and arrival times, distance, map-matched route, on time or late, weather at departure</td><td>Each trip</td></tr>
<tr><td>Vehicles</td><td>Vehicle name and model, odometer, fill-ups (amount, litres), maintenance and costs you enter</td><td>When you enter or confirm them</td></tr>
<tr><td>Family</td><td>Members, sharing levels, leave/arrive events, a log of who viewed your data</td><td>Only if you join a family</td></tr>
<tr><td>Device</td><td>Push notification token, Live Activity tokens (iOS), language, operating system</td><td>When you allow notifications</td></tr>
<tr><td>Diagnostics and usage</td><td>Technical logs of trip recording; about ten anonymous usage events through Firebase Analytics (e.g. setup completed, route suggestion accepted)</td><td>While you use the app</td></tr>
</tbody></table></div>
<p><strong>We do not collect:</strong> contacts, photos, microphone, message content, payment information, or an advertising ID for advertising.</p>
"""),
        ("use", "How we use data", """
<ul>
<li><strong>Departure times:</strong> traffic and weather on your route, combined with how long your trips really take you, to suggest when to leave.</li>
<li><strong>Recording trips:</strong> noticing when you leave one place and reach another, even with the app closed, to update the Live Activity, widget, trip notification and history.</li>
<li><strong>Learning routes:</strong> matching the GPS traces of the first few trips to the map to find the road you actually take.</li>
<li><strong>Notifications:</strong> traffic and weather alerts, maintenance and low-fuel reminders, the weekly recap, trip confirmation questions.</li>
<li><strong>Vehicles:</strong> adding up each vehicle's distance for maintenance and the fuel left.</li>
<li><strong>Family:</strong> telling loved ones you left or arrived, at the level you chose to share.</li>
<li><strong>Reliability:</strong> diagnostic logs and anonymous usage events help us fix trip recording and see which features help.</li>
</ul>
<p>Legal basis: your consent (location, motion and notification permissions, which you can withdraw at any time in your device settings) and providing the service you asked for.</p>
<p><strong>Aggregated data:</strong> some figures are pooled across users without being tied to anyone, such as the typical travel time of a vehicle type, or the location of a fuel station several people confirmed filling up at. Aggregates cannot identify you.</p>
<p>We <strong>do not sell</strong> personal data, use it for advertising or build advertising profiles.</p>
"""),
        ("sharing", "Processors and sharing", """
<p>Gooove relies on these providers. Each receives only what its job needs and processes it on our instructions:</p>
<div class="table-wrap"><table>
<thead><tr><th>Provider</th><th>Purpose</th><th>Data received</th></tr></thead>
<tbody>
<tr><td>Supabase</td><td>Servers, database, sign-in</td><td>All account data listed above</td></tr>
<tr><td>Google Firebase</td><td>Push notifications (Android, iOS); anonymous usage statistics</td><td>Push token, notification content; usage events</td></tr>
<tr><td>Apple</td><td>Push notifications and Live Activities on iOS; Sign in with Apple; weather data (Apple Weather)</td><td>Push tokens, displayed content; coordinates to get weather for</td></tr>
<tr><td>Google</td><td>Sign in with Google</td><td>Sign-in details you agree to share</td></tr>
<tr><td>Mapbox</td><td>Maps, address search, directions, matching GPS traces to roads</td><td>Coordinates of places and routes, traces to match</td></tr>
<tr><td>VIETMAP</td><td>Routes and traffic in Vietnam</td><td>Start, end and route coordinates</td></tr>
<tr><td>OpenWeatherMap</td><td>Weather along the route</td><td>Coordinates of points on the route</td></tr>
<tr><td>DeepSeek</td><td>Identifying a vehicle model when you tap "Identify model"</td><td>Only the vehicle name you type, nothing else</td></tr>
</tbody></table></div>
<p>Fuel prices are read from Petrolimex's public website; fuel stations and garages come from OpenStreetMap and Overture Maps. None of your data is sent to these sources.</p>
<p><strong>Family:</strong> if you join a family, members see your data at the level you choose for each of them: Basic (leaving and arriving at saved places, the trip underway) or Advanced (also stops over 7 days and vehicles). You can change or pause it at any time.</p>
<p>We may disclose data where the law requires it or on a valid request from a competent authority.</p>
"""),
        ("retention", "Storage, security and retention", """
<ul>
<li><strong>On your phone:</strong> data waiting to be sent is kept in an encrypted database whose key lives in the Keychain (iOS) or Keystore (Android). It is not backed up to iCloud or Google and does not move to another device.</li>
<li><strong>In transit:</strong> every connection to our servers uses HTTPS.</li>
<li><strong>On our servers:</strong> each account can only read its own data (row-level access control). Servers may be located outside Vietnam; data transferred there keeps the protection described in this policy.</li>
</ul>
<h3>Retention</h3>
<div class="table-wrap"><table>
<thead><tr><th>Data</th><th>Kept for</th></tr></thead>
<tbody>
<tr><td>Raw GPS points of a trip on the phone</td><td>Deleted as soon as they reach the server</td></tr>
<tr><td>Detailed movement traces on the server</td><td>7 days, then only the computed distance and route are kept</td></tr>
<tr><td>Family leave/arrive events, the "who viewed" log, family notifications sent</td><td>7 days</td></tr>
<tr><td>Anonymous accounts no longer used (e.g. the app was removed)</td><td>Deleted automatically after about 30 days of inactivity</td></tr>
<tr><td>Everything else in your account</td><td>Until you delete your account</td></tr>
</tbody></table></div>
"""),
        ("rights", "Your rights and choices", f"""
<p>Under Vietnam's personal data protection law (and the GDPR if you are in the European Union), you can:</p>
<ul>
<li>know and access your data; most of it is shown in the app (trips, vehicles, places, family);</li>
<li>correct it: change places, schedules, vehicles, the vehicle of each trip;</li>
<li>withdraw consent: turn off location, motion or notifications in your device settings; turn off each kind of notification in Gooove's Settings;</li>
<li>delete it: <strong>Settings → Delete all data</strong> deletes your account and all server data at once (see <a href="../account-deletion/">Delete account</a>);</li>
<li>ask for a copy, object to or restrict processing, and complain to a data protection authority.</li>
</ul>
<p>Send requests to <a href="mailto:{EMAIL}">{EMAIL}</a>. We reply within 30 days.</p>
"""),
        ("children", "Children", """
<p>Gooove is not intended for children under 13, and we do not knowingly collect data from children under 13. If you believe a child has used Gooove, contact us and we will delete the data.</p>
"""),
        ("changes", "Changes to this policy", """
<p>When this policy changes we update this page and its effective date. For significant changes (such as a new kind of data or a new recipient) we tell you in the app before they apply.</p>
"""),
        ("contact", "Contact", f"""
<p>{OPERATOR['en']} — email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""),
    ]
    return {
        "title": "Privacy Policy — Gooove",
        "description": "What Gooove collects, why, who it is shared with, how long it is kept and how to delete it.",
        "body": lambda up: doc("Legal", "Privacy Policy", "This policy explains how Gooove handles your personal data.", "en", "Contents", items),
    }


# --------------------------------------------------------------------------
# Terms of use
# --------------------------------------------------------------------------

def terms(lang: str):
    if lang == "vi":
        items = [
            ("scope", "Phạm vi và chấp nhận", f"""
<p>Các điều khoản này là thoả thuận giữa bạn và {OPERATOR['vi']} về việc dùng ứng dụng Gooove. Khi cài đặt hoặc sử dụng Gooove, bạn đồng ý với các điều khoản này và <a href="../privacy/">Chính sách quyền riêng tư</a>. Nếu không đồng ý, vui lòng không sử dụng ứng dụng.</p>
"""),
            ("safety", "An toàn giao thông là trên hết", """
<div class="note warn"><p><strong>Không thao tác với điện thoại khi đang lái xe.</strong> Luôn tuân thủ luật giao thông, biển báo và hướng dẫn của người điều khiển giao thông. Gooove không phải là ứng dụng dẫn đường từng ngã rẽ.</p></div>
<ul>
<li>Giờ đi, thời gian di chuyển, tình trạng kẹt xe và thời tiết là <strong>ước tính</strong> dựa trên dữ liệu của bên thứ ba và các chuyến trước của bạn; chúng có thể sai, chậm hoặc không có.</li>
<li>Nhắc bảo dưỡng, lượng xăng còn lại, giá xăng và chi phí là ước tính tham khảo, không thay cho kiểm tra của thợ hoặc sổ bảo dưỡng của nhà sản xuất.</li>
<li>Bạn tự quyết định lúc nào đi, đi đường nào và có bảo dưỡng xe hay không.</li>
</ul>
"""),
            ("use", "Sử dụng hợp lệ", """
<p>Bạn đồng ý không:</p>
<ul>
<li>dùng tính năng Gia đình để theo dõi một người mà không có sự đồng ý của họ; chỉ mời người tự nguyện tham gia và để họ tự chọn mức chia sẻ;</li>
<li>can thiệp, dò quét, khai thác lỗ hổng hoặc làm quá tải dịch vụ; truy cập dữ liệu của người khác;</li>
<li>dịch ngược, sao chép hoặc bán lại ứng dụng ngoài phạm vi pháp luật cho phép;</li>
<li>dùng Gooove cho mục đích trái pháp luật.</li>
</ul>
"""),
            ("features", "Tính năng, quyền thiết bị và dịch vụ bên thứ ba", """
<p>Một số tính năng cần quyền vị trí "Luôn luôn"/"Cho phép mọi lúc", quyền chuyển động và thông báo. Không cấp quyền thì các tính năng đó không hoạt động. Ghi vị trí trong nền có thể làm tăng mức dùng pin.</p>
<p>Gooove dùng bản đồ, chỉ đường, giao thông và thời tiết từ Mapbox, VIETMAP, OpenWeatherMap và Apple Weather; dữ liệu địa điểm từ OpenStreetMap (© những người đóng góp OpenStreetMap, giấy phép ODbL) và Overture Maps Foundation. Các dịch vụ này có điều khoản riêng và có thể thay đổi hoặc ngừng mà chúng tôi không kiểm soát được.</p>
"""),
            ("price", "Phí sử dụng", """
<p>Gooove hiện được cung cấp miễn phí. Nếu sau này có tính năng trả phí, giá và điều kiện sẽ được nêu rõ trước khi bạn mua, qua App Store hoặc Google Play.</p>
"""),
            ("ip", "Quyền sở hữu và phản hồi", """
<p>Ứng dụng, giao diện, mã nguồn và thương hiệu Gooove thuộc về chúng tôi. Bạn được cấp quyền sử dụng cá nhân, không độc quyền, không chuyển nhượng. Dữ liệu bạn nhập vẫn là của bạn. Nếu bạn gửi góp ý, chúng tôi có thể dùng góp ý đó để cải thiện Gooove mà không có nghĩa vụ với bạn.</p>
"""),
            ("liability", "Giới hạn trách nhiệm", """
<p>Gooove được cung cấp "như hiện có". Trong phạm vi pháp luật cho phép, chúng tôi không chịu trách nhiệm về thiệt hại gián tiếp hoặc hệ quả, kể cả việc đến muộn, lỡ hẹn, hỏng hóc xe hay chi phí phát sinh từ việc dựa vào các ước tính của ứng dụng. Không điều khoản nào loại trừ trách nhiệm mà pháp luật Việt Nam không cho phép loại trừ, hoặc quyền của người tiêu dùng theo pháp luật.</p>
"""),
            ("end", "Chấm dứt và thay đổi", """
<p>Bạn có thể ngừng dùng Gooove và xoá dữ liệu bất cứ lúc nào (<a href="../account-deletion/">Xoá tài khoản</a>). Chúng tôi có thể tạm ngưng tài khoản vi phạm các điều khoản này. Chúng tôi có thể cập nhật điều khoản; thay đổi quan trọng sẽ được báo trong app trước khi có hiệu lực. Tiếp tục sử dụng sau đó nghĩa là bạn đồng ý với bản mới.</p>
"""),
            ("law", "Luật áp dụng", """
<p>Các điều khoản này được điều chỉnh bởi pháp luật Việt Nam. Tranh chấp trước hết được giải quyết bằng thương lượng; nếu không thành, sẽ do toà án có thẩm quyền tại Việt Nam giải quyết.</p>
"""),
            ("contact", "Liên hệ", f"""
<p>{OPERATOR['vi']} — email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""),
        ]
        return {
            "title": "Điều khoản sử dụng — Gooove",
            "description": "Điều khoản sử dụng ứng dụng Gooove.",
            "body": lambda up: doc("Pháp lý", "Điều khoản sử dụng", "Vui lòng đọc kỹ trước khi dùng Gooove.", "vi", "Nội dung", items),
        }

    items = [
        ("scope", "Scope and acceptance", f"""
<p>These terms are an agreement between you and {OPERATOR['en']} about using the Gooove app. By installing or using Gooove you accept these terms and the <a href="../privacy/">Privacy Policy</a>. If you do not agree, please do not use the app.</p>
"""),
        ("safety", "Road safety comes first", """
<div class="note warn"><p><strong>Do not use your phone while driving.</strong> Always follow traffic laws, signs and the instructions of traffic officers. Gooove is not a turn-by-turn navigation app.</p></div>
<ul>
<li>Departure times, journey times, traffic and weather are <strong>estimates</strong> based on third-party data and your previous trips; they can be wrong, late or missing.</li>
<li>Maintenance reminders, fuel left, fuel prices and costs are estimates for reference, not a substitute for a mechanic's check or the manufacturer's service schedule.</li>
<li>You decide when to leave, which road to take and whether to service your vehicle.</li>
</ul>
"""),
        ("use", "Acceptable use", """
<p>You agree not to:</p>
<ul>
<li>use Family to follow someone without their consent; only invite people who want to join, and let them choose their own sharing level;</li>
<li>interfere with, probe, exploit or overload the service, or access other people's data;</li>
<li>reverse engineer, copy or resell the app beyond what the law allows;</li>
<li>use Gooove for anything unlawful.</li>
</ul>
"""),
        ("features", "Features, permissions and third-party services", """
<p>Some features need "Always" / "Allow all the time" location, motion and notification access. Without them those features do not work. Background location can increase battery use.</p>
<p>Gooove uses maps, directions, traffic and weather from Mapbox, VIETMAP, OpenWeatherMap and Apple Weather, and place data from OpenStreetMap (© OpenStreetMap contributors, ODbL) and the Overture Maps Foundation. These services have their own terms and may change or stop outside our control.</p>
"""),
        ("price", "Price", """
<p>Gooove is currently free. If paid features are added, their price and terms will be shown before you buy, through the App Store or Google Play.</p>
"""),
        ("ip", "Ownership and feedback", """
<p>The app, its design, code and the Gooove brand belong to us. You get a personal, non-exclusive, non-transferable licence to use it. The data you enter remains yours. If you send feedback, we may use it to improve Gooove with no obligation to you.</p>
"""),
        ("liability", "Limitation of liability", """
<p>Gooove is provided "as is". To the extent the law allows, we are not liable for indirect or consequential loss, including arriving late, missed appointments, vehicle damage or costs arising from relying on the app's estimates. Nothing here excludes liability that Vietnamese law does not allow to be excluded, or your statutory consumer rights.</p>
"""),
        ("end", "Termination and changes", """
<p>You can stop using Gooove and delete your data at any time (<a href="../account-deletion/">Delete account</a>). We may suspend an account that breaks these terms. We may update these terms; significant changes are announced in the app before they apply. Continuing to use Gooove afterwards means you accept the new version.</p>
"""),
        ("law", "Governing law", """
<p>These terms are governed by the laws of Vietnam. Disputes are first settled by negotiation; failing that, by a competent court in Vietnam.</p>
"""),
        ("contact", "Contact", f"""
<p>{OPERATOR['en']} — email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""),
    ]
    return {
        "title": "Terms of Use — Gooove",
        "description": "Terms of use for the Gooove app.",
        "body": lambda up: doc("Legal", "Terms of Use", "Please read these terms before using Gooove.", "en", "Contents", items),
    }


# --------------------------------------------------------------------------
# Support
# --------------------------------------------------------------------------

def faq(items: list[tuple[str, str]]) -> str:
    return "".join(f"<details><summary>{q}</summary>{a}</details>" for q, a in items)


def support(lang: str):
    if lang == "vi":
        groups = [
            ("Bắt đầu", [
                ("Tôi có cần tạo tài khoản không?", "<p>Không. Gooove tạo một tài khoản ẩn danh khi bạn mở app lần đầu. Chỉ tính năng Gia đình mới cần Đăng nhập với Apple hoặc Google. Đăng nhập cũng giúp bạn khôi phục dữ liệu khi đổi máy.</p>"),
                ("Vì sao Gooove cần quyền vị trí \"Luôn luôn\"?", "<p>Để nhận biết lúc bạn rời nhà và đến nơi làm việc khi app đã đóng. Gooove dùng vùng địa lý (geofence) do hệ điều hành theo dõi, không bật GPS liên tục. GPS chỉ chạy trong vài chuyến đầu để học đường đi, và khi ghi chạy bộ hoặc đi bộ.</p><p>iOS: <strong>Cài đặt → Gooove → Vị trí → Luôn luôn</strong>, bật Vị trí chính xác. Android: <strong>Cài đặt → Ứng dụng → Gooove → Quyền → Vị trí → Cho phép mọi lúc</strong>.</p>"),
                ("Gooove có làm hao pin không?", "<p>Ít. Sau khi đã học được tuyến, mỗi chuyến chỉ ghi hai thời điểm: lúc ra khỏi vùng xuất phát và lúc vào vùng đích. Tuần đầu (đang học đường) và khi ghi chạy bộ thì dùng GPS nhiều hơn.</p>"),
                ("Đổi giờ đi, ngày đi hoặc địa điểm ở đâu?", "<p>Mở chuyến trên màn hình chính → <strong>Lịch đi</strong> để đổi ngày và giờ. Bạn cũng có thể thêm tuyến thường xuyên khác, chuyến dài, hoặc báo nghỉ hôm nay.</p>"),
            ]),
            ("Thông báo và giờ đi", [
                ("Sao hôm nay tôi không nhận được thông báo?", "<p>Gooove chỉ báo khi có chuyện: kẹt xe đáng kể, đường đóng, mưa to hoặc bão. Ngày đường thông thoáng thì im lặng, giờ đi vẫn hiện trên màn hình chính, widget và Live Activity. Ngày lễ và ngày bạn báo nghỉ cũng không có thông báo.</p>"),
                ("Giờ đi gợi ý chưa đúng với tôi", "<p>Gooove học thời gian đi thật của bạn qua từng chuyến, kể cả thời gian từ lúc định đi đến khi xe lăn bánh. Sau khoảng ba chuyến được ghi đủ (thấy lúc đi và lúc đến), giờ gợi ý sẽ sát hơn. Xem tại chuyến → tab Giờ đi → Thời gian đi của bạn.</p>"),
                ("Không thấy Live Activity trên màn hình khoá (iPhone)", "<p>Kiểm tra <strong>Cài đặt → Gooove → Hoạt động trực tiếp</strong> đang bật và thông báo được phép. Live Activity bắt đầu khoảng 15 phút trước giờ đi, vào ngày có lịch.</p>"),
                ("Android không hiện thông báo chuyến đi", "<p>Cho phép thông báo cho Gooove, và tắt tối ưu hoá pin cho Gooove (<strong>Cài đặt → Ứng dụng → Gooove → Pin → Không hạn chế</strong>). Một số máy (Xiaomi, OPPO, Samsung…) còn có mục tự khởi chạy hoặc ứng dụng ngủ: hãy cho phép Gooove.</p>"),
            ]),
            ("Chuyến đi và xe", [
                ("Một chuyến không được ghi lại", "<p>Thường do quyền vị trí không phải \"Luôn luôn\", điện thoại tắt hoặc không có mạng. Chuyến chờ gửi sẽ tự gửi khi có mạng. Nếu Gooove không chắc, nó sẽ hỏi bạn trong thẻ \"Xác nhận chuyến đi\".</p>"),
                ("Gooove ghi nhầm xe cho một chuyến", "<p>Mở chuyến trong lịch sử và chọn lại xe, hoặc chọn \"Không phải xe của tôi\". Quãng đường bảo dưỡng của các xe được tính lại ngay.</p>"),
                ("Số km hoặc mức xăng chưa đúng", "<p>Vào xe → <strong>Cập nhật odo</strong> và nhập số trên đồng hồ. Hai lần nhập cách nhau đủ xa giúp Gooove tự hiệu chỉnh. Với xăng, ghi một lần đổ đầy bình để Gooove bắt đầu tính.</p>"),
            ]),
            ("Gia đình và quyền riêng tư", [
                ("Mời người thân vào gia đình thế nào?", "<p>Kéo bảng trên màn hình chính lên → thẻ Gia đình → tạo gia đình (cần đăng nhập Apple hoặc Google) → đưa mã QR cho người thân quét, rồi chọn đúng mã hai chữ số hiện trên máy họ.</p>"),
                ("Ai thấy được vị trí của tôi?", "<p>Chỉ thành viên gia đình, và chỉ ở mức bạn chọn cho từng người: Cơ bản hoặc Nâng cao. Bạn có thể hạ mức hoặc tạm dừng bất cứ lúc nào; trang \"Ai đã xem\" cho biết ai đã mở dữ liệu của bạn. Xem thêm <a href=\"../privacy/\">Chính sách quyền riêng tư</a>.</p>"),
                ("Xoá dữ liệu của tôi thế nào?", "<p><strong>Cài đặt → Xoá toàn bộ dữ liệu</strong>. Xem chi tiết ở trang <a href=\"../account-deletion/\">Xoá tài khoản</a>.</p>"),
            ]),
        ]
        contact = f"""
<h2>Liên hệ hỗ trợ</h2>
<p>Email: <a href="mailto:{EMAIL}?subject=Gooove%20h%E1%BB%97%20tr%E1%BB%A3">{EMAIL}</a>. Chúng tôi thường trả lời trong 1–2 ngày làm việc.</p>
<p>Để xử lý nhanh, hãy cho biết: phiên bản Gooove (xem ở trang Gooove trên App Store hoặc Google Play), máy và hệ điều hành, thời điểm xảy ra lỗi, và ảnh chụp màn hình nếu có. Đừng gửi mật khẩu hay mã xác minh.</p>"""
        return {
            "title": "Hỗ trợ — Gooove",
            "description": "Câu hỏi thường gặp và cách liên hệ hỗ trợ Gooove.",
            "body": lambda up: '<main id="main"><p class="eyebrow">Hỗ trợ</p><h1>Chúng tôi có thể giúp gì?</h1><p class="lead">Câu trả lời cho những câu hỏi thường gặp nhất. Không thấy câu bạn cần? Gửi email cho chúng tôi.</p>'
            + "".join(f"<h2>{g}</h2>{faq(q)}" for g, q in groups) + contact + "</main>",
        }

    groups = [
        ("Getting started", [
            ("Do I need an account?", "<p>No. Gooove creates an anonymous account the first time you open it. Only Family needs Sign in with Apple or Google, which also lets you restore your data on a new phone.</p>"),
            ("Why does Gooove need \"Always\" location access?", "<p>To notice when you leave home and arrive at work while the app is closed. Gooove uses geofences monitored by the operating system rather than constant GPS. GPS only runs during your first few trips, to learn your road, and while recording a run or walk.</p><p>iOS: <strong>Settings → Gooove → Location → Always</strong>, with Precise Location on. Android: <strong>Settings → Apps → Gooove → Permissions → Location → Allow all the time</strong>.</p>"),
            ("Does Gooove drain the battery?", "<p>Very little. Once your route is learned, a trip is just two moments: leaving the start area and entering the destination's. The first week (while learning your road) and recording runs use GPS more.</p>"),
            ("Where do I change my times, days or places?", "<p>Open the trip on the home screen → <strong>Schedule</strong> to change days and times. You can also add other regular routes, long trips, or mark today as a day off.</p>"),
        ]),
        ("Notifications and departure times", [
            ("Why didn't I get a notification today?", "<p>Gooove only speaks up when it matters: significant traffic, a road closure, heavy rain or a storm. On a clear day it stays quiet, and the time to leave is still on the home screen, the widget and the Live Activity. Holidays and days off are quiet too.</p>"),
            ("The suggested time doesn't fit me", "<p>Gooove learns how long your trips really take, including the minutes between \"time to go\" and actually moving. After about three fully recorded trips (departure and arrival both seen) it gets closer. See it under the trip → Departures → Your travel time.</p>"),
            ("No Live Activity on my Lock Screen (iPhone)", "<p>Check that <strong>Settings → Gooove → Live Activities</strong> is on and notifications are allowed. A Live Activity starts about 15 minutes before departure on scheduled days.</p>"),
            ("No trip notification on Android", "<p>Allow notifications for Gooove and turn off battery optimisation for it (<strong>Settings → Apps → Gooove → Battery → Unrestricted</strong>). Some phones (Xiaomi, OPPO, Samsung…) also have autostart or sleeping-apps settings: allow Gooove there.</p>"),
        ]),
        ("Trips and vehicles", [
            ("A trip wasn't recorded", "<p>Usually location is not set to \"Always\", or the phone was off or offline. Queued trips are sent once you are back online. When Gooove is unsure, it asks you on the \"Confirm your trips\" card.</p>"),
            ("A trip is on the wrong vehicle", "<p>Open the trip in your history and pick the right vehicle, or choose \"Not my vehicle\". Maintenance distance is recalculated at once.</p>"),
            ("Mileage or fuel level looks wrong", "<p>Open the vehicle → <strong>Update odometer</strong> and enter the dial reading. Two readings far enough apart let Gooove calibrate itself. For fuel, log one full tank so Gooove has a starting point.</p>"),
        ]),
        ("Family and privacy", [
            ("How do I invite family?", "<p>Pull up the home screen's sheet → Family card → create a family (needs Apple or Google sign-in) → let your family member scan the QR code, then pick the two-digit code shown on their phone.</p>"),
            ("Who can see my location?", "<p>Only family members, and only at the level you chose for each: Basic or Advanced. Lower it or pause at any time; \"Who viewed\" shows who opened your data. See the <a href=\"../privacy/\">Privacy Policy</a>.</p>"),
            ("How do I delete my data?", "<p><strong>Settings → Delete all data</strong>. Details on the <a href=\"../account-deletion/\">Delete account</a> page.</p>"),
        ]),
    ]
    contact = f"""
<h2>Contact support</h2>
<p>Email: <a href="mailto:{EMAIL}?subject=Gooove%20support">{EMAIL}</a>. We usually reply within 1–2 working days.</p>
<p>To help us help you, include your Gooove version (shown on Gooove's App Store or Google Play page), your phone and OS version, when the problem happened, and a screenshot if you can. Never send passwords or verification codes.</p>"""
    return {
        "title": "Support — Gooove",
        "description": "Frequently asked questions and how to contact Gooove support.",
        "body": lambda up: '<main id="main"><p class="eyebrow">Support</p><h1>How can we help?</h1><p class="lead">Answers to the most common questions. Can\'t find yours? Email us.</p>'
        + "".join(f"<h2>{g}</h2>{faq(q)}" for g, q in groups) + contact + "</main>",
    }


# --------------------------------------------------------------------------
# Account deletion
# --------------------------------------------------------------------------

def account_deletion(lang: str):
    if lang == "vi":
        body = f"""
<main id="main"><p class="eyebrow">Tài khoản</p><h1>Xoá tài khoản và dữ liệu</h1>
<p class="lead">Bạn có thể xoá tài khoản Gooove và toàn bộ dữ liệu liên quan bất cứ lúc nào, ngay trong ứng dụng.</p>
<h2>Xoá trong ứng dụng</h2>
<ol class="steps">
<li>Mở Gooove, chạm biểu tượng <strong>bánh răng</strong> ở góc trên bên phải màn hình chính để vào <strong>Cài đặt</strong>.</li>
<li>Kéo xuống cuối, chọn <strong>Xoá toàn bộ dữ liệu</strong>.</li>
<li>Xác nhận. Gooove xoá tài khoản trên máy chủ, rồi xoá dữ liệu trên máy và đưa bạn về màn hình bắt đầu.</li>
</ol>
<div class="note warn"><p><strong>Không thể hoàn tác.</strong> Dữ liệu bị xoá ngay và vĩnh viễn; chúng tôi không giữ bản sao lưu để khôi phục.</p></div>
<h2>Những gì bị xoá</h2>
<ul>
<li>Tài khoản (kể cả liên kết Đăng nhập với Apple/Google) và cài đặt.</li>
<li>Địa điểm, lịch đi, tuyến đường đã học, mọi chuyến đi và vết di chuyển.</li>
<li>Xe, số km, đổ xăng, bảo dưỡng, chi phí, tiệm sửa xe.</li>
<li>Gia đình: tư cách thành viên, mức chia sẻ, sự kiện và nhật ký liên quan đến bạn. Nếu bạn là chủ gia đình, quyền chủ được chuyển cho thành viên lâu nhất.</li>
<li>Mã nhận thông báo, lịch sử thông báo, nhật ký chẩn đoán.</li>
<li>Trên máy: cơ sở dữ liệu mã hoá, khoá mã hoá, vùng geofence, bộ ghi di chuyển, hộp thư thông báo.</li>
</ul>
<h2>Những gì còn lại</h2>
<ul>
<li>Số liệu gộp không gắn với ai (ví dụ thời gian đi trung bình của một loại xe, vị trí một cây xăng nhiều người đã xác nhận). Chúng không cho phép nhận ra bạn.</li>
<li>Sự kiện sử dụng ẩn danh của Firebase Analytics, không gắn với tài khoản, được Google tự xoá theo thời hạn lưu giữ của dịch vụ.</li>
</ul>
<h2>Không mở được ứng dụng?</h2>
<p><strong>Tài khoản ẩn danh</strong> (bạn chưa từng đăng nhập Apple/Google): nếu bạn đã gỡ Gooove, tài khoản và dữ liệu sẽ tự động bị xoá sau khoảng 30 ngày không hoạt động.</p>
<p><strong>Tài khoản đã liên kết Apple hoặc Google</strong>: gửi email tới <a href="mailto:{EMAIL}?subject=Y%C3%AAu%20c%E1%BA%A7u%20xo%C3%A1%20t%C3%A0i%20kho%E1%BA%A3n%20Gooove">{EMAIL}</a> từ địa chỉ email của tài khoản đó, tiêu đề "Yêu cầu xoá tài khoản Gooove". Chúng tôi có thể hỏi thêm để xác minh bạn là chủ tài khoản, và sẽ xoá trong vòng 30 ngày, rồi báo lại cho bạn.</p>
<p>Bạn cũng có thể chỉ xoá một phần dữ liệu: tắt thông báo, rời gia đình, xoá xe hoặc tuyến trong app, hoặc gửi email cho chúng tôi.</p>
</main>"""
        return {
            "title": "Xoá tài khoản — Gooove",
            "description": "Cách xoá tài khoản Gooove và toàn bộ dữ liệu, những gì bị xoá và những gì còn lại.",
            "body": lambda up: body,
        }

    body = f"""
<main id="main"><p class="eyebrow">Account</p><h1>Delete your account and data</h1>
<p class="lead">You can delete your Gooove account and all its data at any time, right in the app.</p>
<h2>Delete in the app</h2>
<ol class="steps">
<li>Open Gooove and tap the <strong>gear</strong> at the top right of the home screen to open <strong>Settings</strong>.</li>
<li>Scroll to the bottom and choose <strong>Delete all data</strong>.</li>
<li>Confirm. Gooove deletes your account on the server, then the data on your phone, and takes you back to the start.</li>
</ol>
<div class="note warn"><p><strong>This cannot be undone.</strong> Data is deleted at once and permanently; we keep no backup to restore it from.</p></div>
<h2>What is deleted</h2>
<ul>
<li>Your account (including Sign in with Apple/Google links) and settings.</li>
<li>Places, schedules, learned routes, every trip and movement trace.</li>
<li>Vehicles, mileage, fill-ups, maintenance, costs, garages.</li>
<li>Family: your membership, sharing levels, and events and logs about you. If you own the family, ownership passes to its longest-standing member.</li>
<li>Push tokens, notification history, diagnostic logs.</li>
<li>On your phone: the encrypted database, its key, geofences, the movement recorder and the notification inbox.</li>
</ul>
<h2>What remains</h2>
<ul>
<li>Aggregated figures tied to no one (such as the typical travel time of a vehicle type, or a fuel station several people confirmed). They cannot identify you.</li>
<li>Anonymous Firebase Analytics usage events, not linked to your account, which Google deletes under that service's retention period.</li>
</ul>
<h2>Can't open the app?</h2>
<p><strong>Anonymous accounts</strong> (you never signed in with Apple/Google): if you removed Gooove, the account and its data are deleted automatically after about 30 days of inactivity.</p>
<p><strong>Accounts linked to Apple or Google</strong>: email <a href="mailto:{EMAIL}?subject=Gooove%20account%20deletion%20request">{EMAIL}</a> from that account's email address with the subject "Gooove account deletion request". We may ask for more to confirm you own the account, delete it within 30 days and let you know.</p>
<p>You can also delete only some data: turn off notifications, leave a family, delete a vehicle or a route in the app, or email us.</p>
</main>"""
    return {
        "title": "Delete account — Gooove",
        "description": "How to delete your Gooove account and all its data, what is deleted and what remains.",
        "body": lambda up: body,
    }


PAGES = {
    "home": {l: home(l) for l in ("vi", "en")},
    "privacy": {l: privacy(l) for l in ("vi", "en")},
    "terms": {l: terms(l) for l in ("vi", "en")},
    "support": {l: support(l) for l in ("vi", "en")},
    "account-deletion": {l: account_deletion(l) for l in ("vi", "en")},
}

NOT_FOUND = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Không tìm thấy trang — Gooove</title>
<link rel="stylesheet" href="/Gooove-docs/assets/site.css"></head><body>
<main id="main"><p class="eyebrow">404</p><h1>Không tìm thấy trang</h1>
<p class="lead">Trang bạn tìm không tồn tại. · This page does not exist.</p>
<p><a class="button" href="/Gooove-docs/">Về trang chủ · Home</a></p></main></body></html>
"""
