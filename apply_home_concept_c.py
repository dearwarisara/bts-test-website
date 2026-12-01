"""Apply the selected BTS homepage concept C while retaining the original BTS video.

The checked-in design prototype is the source for both language variants. Existing
shared navigation/footer, local routes, and the official BTS hero video remain in
place. Run after apply_editorial_design.py in the full site build.
"""

from pathlib import Path
from shutil import copyfile
import re
from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent
PROTOTYPE = ROOT / 'design' / 'home-c-prototype.html'
CSS_SOURCE = ROOT / 'design' / 'home-c-prototype.css'
PROTOTYPE_CLASSES = {
    cls
    for node in BeautifulSoup(PROTOTYPE.read_text(encoding='utf8'), 'html.parser').select('main [class]')
    for cls in node.get('class', [])
}


def prefix_classes(css: str) -> str:
    """Keep the new scene styles isolated from the legacy homepage CSS."""
    return re.sub(
        r'\.([a-zA-Z][\w-]*)',
        lambda match: '.c-' + match.group(1) if match.group(1) in PROTOTYPE_CLASSES else match.group(0),
        css,
    )

TRANSLATIONS = {
    'เชื่อมต่อเมือง ผู้คน และโอกาส': 'Connecting the city, people and opportunities',
    'เพื่อการเติบโตที่เดินหน้าไปด้วยกัน': 'Moving forward together',
    'รู้จักบีทีเอสกรุ๊ป': 'Discover BTS Group',
    'เกี่ยวกับบีทีเอสกรุ๊ป': 'About BTS Group',
    'เราขับเคลื่อนเมือง': 'We move the city',
    'ให้ก้าวต่อไป': 'forward',
    'จากโครงข่ายการเดินทางที่เชื่อมกรุงเทพฯ สู่ระบบนิเวศธุรกิจที่ขยายโอกาสให้ผู้คน เมือง และพันธมิตร':
        'From Bangkok’s connected rail network to a business ecosystem that opens up opportunities for people, the city and our partners.',
    'สำรวจธุรกิจของเรา': 'Explore our businesses',
    '3 ธุรกิจที่เชื่อม': 'Three businesses.',
    'ทุกความเป็นไปได้': 'Endless connections.',
    'การเดินทาง สื่อ และความร่วมมือ ทำงานร่วมกันเพื่อสร้างคุณค่าที่มากกว่า':
        'Mobility, media and partnerships work together to create more value.',
    'การเดินทางและระบบขนส่ง': 'Mobility and transportation',
    'สื่อโฆษณาและการตลาด': 'Media and marketing',
    'พันธมิตรและการลงทุน': 'Partnerships and investment',
    'เมืองที่เชื่อมถึงกัน': 'A connected city',
    'คือเมืองที่ไปต่อได้': 'keeps moving forward',
    'เติบโตด้วยความเชื่อมั่น': 'Growing with confidence',
    'ข้อมูลผลประกอบการและเอกสารสำคัญสำหรับนักลงทุน BTS Group':
        'Performance and essential documents for BTS Group investors.',
    'ข้อมูลสำคัญทางการเงิน': 'Key Financial Data',
    'ไตรมาส 1 ปี 2569/70': 'Q1 FY2026/27',
    'รายได้รวม': 'Total Revenue',
    'ล้านบาท': 'THB million',
    'EBITDA · ล้านบาท': 'EBITDA · THB million',
    'กำไร (ขาดทุน) สุทธิส่วนของผู้ถือหุ้น · ล้านบาท': 'Profit (loss) attributable to owners · THB million',
    'ข้อมูลที่ชัดเจน เพื่อทุกการตัดสินใจ ↗': 'Clear information for every decision ↗',
    'เอกสารล่าสุด': 'Latest Documents',
    'รายงานประจำปี': 'Annual Reports',
    'เอกสารนำเสนอ': 'Investor Presentations',
    'กิจกรรมนักลงทุน': 'Investor Events',
    'เติบโตไปพร้อม': 'Growing alongside',
    'เมืองและผู้คน': 'the city and its people',
    'สร้างคุณค่าระยะยาวด้วยความรับผิดชอบต่อสิ่งแวดล้อม สังคม และการกำกับดูแลกิจการที่ดี':
        'Creating long-term value through environmental responsibility, social progress and good governance.',
    'สำรวจความยั่งยืน': 'Explore Sustainability',
    'สิ่งแวดล้อม': 'Environment',
    'สังคม': 'Society',
    'ธรรมาภิบาล': 'Governance',
    'เรื่องราวล่าสุด': 'Latest Stories',
    'ข่าวสารทั้งหมด': 'All News',
    '11 พฤศจิกายน 2569': '11 November 2026',
    'ส่งต่อพลังแห่งการให้': 'Sharing the power of giving',
    'Give Blood Now ครั้งที่ 4': 'Give Blood Now, 4th edition',
    'อ่านเพิ่มเติม ↗': 'Read more ↗',
    'บีทีเอส กรุ๊ปฯ ร่วมงานคอนเสิร์ตการกุศลรอบพิเศษ มูลนิธิพลังน้ำใจไทย':
        'BTS Group joins a special charity concert for the Power of Thai Foundation.',
    '27 ตุลาคม 2569 เป็นวันซื้อขายวันสุดท้ายของ BTS-W8':
        '27 October 2026 is the last trading day of BTS-W8.',
    'พฤศจิกายน': 'November',
    'ตุลาคม': 'October',
    '2569': '2026',
}

LINKS = {
    '.hero-inner .button': 'about/our-ambition/',
    '.story-copy .text-action': 'our-business/business-overview/',
    '.business-photo': 'our-business/move/',
    '.investor-photo': 'investor-relations/home/',
    '.documents a:nth-of-type(1)': 'investor-relations/document/yearly-reports/',
    '.documents a:nth-of-type(2)': 'investor-relations/document/investor-presentation/',
    '.documents a:nth-of-type(3)': 'investor-relations/document/shareholder-meetings/',
    '.sustain-copy .button': 'sustainability/sustainability-at-bts-group/',
    '.news .text-action': 'update/news-event/',
    '.lead-news': 'detail/cbf01848ae5a/',
    '.news-card:nth-of-type(2)': 'detail/6d3848547c94/',
    '.news-card:nth-of-type(3)': 'library/204615-ae4fd4/',
}

BUSINESSES = (
    ('move', 'business/move-glam.webp', 'our-business/move/'),
    ('mix', 'business/mix.jpg', 'our-business/mix/'),
    ('match', 'business/match.webp', 'our-business/match/'),
)


def render(lang: str):
    file = ROOT / 'dist' / lang / 'home' / 'index.html'
    page = BeautifulSoup(file.read_text(encoding='utf8'), 'html.parser')
    prototype = BeautifulSoup(PROTOTYPE.read_text(encoding='utf8'), 'html.parser')
    main = page.select_one('main#main')
    old_video = page.select_one('main#main video')
    assert main and old_video and old_video.select_one('source[src*="video-banner.mp4"]')
    old_video.extract()

    new_sections = [section.extract() for section in prototype.select('main > section')]
    for section in list(main.find_all('section', recursive=False)):
        section.decompose()
    for section in new_sections:
        main.append(section)

    hero = main.select_one('.hero')
    hero.select_one('.hero-img').replace_with(old_video)
    hero.video['class'] = ['hero-video-c']
    hero['aria-label'] = 'วิดีโอแนะนำ BTS Group' if lang == 'th' else 'BTS Group corporate video'
    hero.select_one('.hero-bottom span').string = 'BTS GROUP / 2026'
    scroll = hero.select_one('.hero-bottom span:last-child')
    scroll.name = 'a'
    scroll['href'] = '#story'

    asset_paths = {
        'assets/move-glam.webp': '/assets/business/move-glam.webp',
        'assets/mix.jpg': '/assets/business/mix.jpg',
        'assets/match.webp': '/assets/business/match.webp',
        'assets/sustainability-bangkok-sunset.webp': '/assets/sustainability-bangkok-sunset.webp',
        'assets/financial-architecture-panel.png': '/assets/financial-architecture-panel.png',
        'assets/news-blood.webp': '/assets/covers/8d9cf9eaa9bfb9ee-cover.webp',
    }
    for img in main.select('img[src]'):
        img['src'] = asset_paths[img['src']]

    # Tabs change the featured image, caption, and destination; the large image
    # remains a real local link to the selected business page.
    business_photo = main.select_one('.business-photo')
    business_photo.name = 'a'
    business_photo['href'] = f'/{lang}/our-business/move/'
    business_photo['aria-label'] = 'MOVE'
    for index, (key, asset, route) in enumerate(BUSINESSES):
        tab = main.select('.business-tab')[index]
        tab.name = 'button'
        tab['type'] = 'button'
        tab['data-business'] = key
        tab['data-image'] = '/assets/' + asset
        tab['data-href'] = f'/{lang}/{route}'
        tab['aria-pressed'] = str(index == 0).lower()
    main.select_one('.business-pager b:first-child').name = 'button'
    main.select_one('.business-pager b:last-child').name = 'button'
    for button, direction in zip(main.select('.business-pager button'), (-1, 1)):
        button['type'] = 'button'
        button['data-step'] = str(direction)
        button['aria-label'] = ('Previous business' if direction == -1 else 'Next business')

    # Make whole news tiles and sustainability dimensions navigable.
    main.select_one('.investor-photo').name = 'a'
    for tag in main.select('.news article'):
        tag.name = 'a'
    for tag in main.select('.sustain-side > div'):
        tag.name = 'a'
    for tag, route in zip(main.select('.sustain-side > a'), (
        'sustainability/environmental-sustainability/',
        'sustainability/social-sustainability/',
        'corporate-governance/at-a-glance/',
    )):
        tag['href'] = f'/{lang}/{route}'
    for selector, route in LINKS.items():
        tag = main.select_one(selector)
        assert tag, selector
        tag['href'] = f'/{lang}/{route}'
    main.select_one('.news-card:nth-of-type(2)')['href'] = f'/{lang}/detail/6d3848547c94/'
    main.select_one('.news-card:nth-of-type(3)')['href'] = f'/{lang}/library/204615-ae4fd4/'

    if lang == 'en':
        for selector, route in (
            ('.lead-news', 'detail/1c401fa778a8/'),
            ('.news-card:nth-of-type(2)', 'detail/5b8a603c7df8/'),
            ('.news-card:nth-of-type(3)', 'library/204616-5f17cd/'),
        ):
            main.select_one(selector)['href'] = f'/en/{route}'

    if lang == 'en':
        for text in list(main.find_all(string=True)):
            if isinstance(text, NavigableString) and text.strip() in TRANSLATIONS:
                text.replace_with(str(text).replace(text.strip(), TRANSLATIONS[text.strip()]))
        for img in main.select('img'):
            img['alt'] = {
                'เมืองและระบบขนส่ง': 'Bangkok skyline and rail transit',
                'ธุรกิจ MOVE ของ BTS': 'BTS MOVE business',
                'สถาปัตยกรรมธุรกิจ': 'Corporate architecture',
                'ความยั่งยืนของกรุงเทพฯ': 'Bangkok and sustainable urban growth',
                'กิจกรรมบริจาคเลือด BTS Group': 'BTS Group blood donation activity',
            }.get(img.get('alt', ''), img.get('alt', ''))

    for node in main.select('[class]'):
        node['class'] = [f'c-{cls}' if cls in PROTOTYPE_CLASSES else cls for cls in node['class']]

    page.html['data-v'] = 'c'
    page.body['class'] = list(dict.fromkeys(page.body.get('class', []) + ['ttw-home']))
    page.body['data-path'] = f'/{lang}/home'
    for existing in page.select('link[href*="ttw-home.css"], script[src*="ttw-home.js"]'):
        existing.decompose()
    link = page.new_tag('link', rel='stylesheet', href='/ttw-home.css?v=1')
    page.head.append(link)
    for script in page.select('script[src*="business-glam.js"]'):
        script.decompose()
    script = page.new_tag('script', src='/ttw-home.js?v=1', defer=True)
    page.body.append(script)
    file.write_text(str(page), encoding='utf8')


def write_css():
    css = CSS_SOURCE.read_text(encoding='utf8')
    # Retain the site's shared corporate footer; prototype footer selectors do
    # not belong in this homepage-only stylesheet.
    css = css.replace('footer{', '.ttw-prototype-footer{')
    css = css.replace('html[data-v=b] footer{', 'html[data-v=b] .ttw-prototype-footer{')
    css = css.replace('html[data-v=c] footer{', 'html[data-v=c] .ttw-prototype-footer{')
    css += '\n' + (ROOT / 'design' / 'home-c-overrides.css').read_text(encoding='utf8')
    css = prefix_classes(css)
    css = css.replace('h1,h2,h3,p{margin:0}', '')
    css = css.replace('img{display:block;width:100%}', '')
    css = css.replace('a{color:inherit;text-decoration:none}', '')
    (ROOT / 'dist' / 'ttw-home.css').write_text(css, encoding='utf8')


if __name__ == '__main__':
    write_css()
    for language in ('th', 'en'):
        render(language)
    copyfile(ROOT / 'dist' / 'th' / 'home' / 'index.html', ROOT / 'dist' / 'index.html')
    print('Applied BTS concept C to Thai and English homepages; original hero video retained.')
