export const SITE_ORIGIN = 'https://font.karawangdev.com';
export const REPO_URL = 'https://github.com/karawangdev/karawang-font';

export interface FontStyleItem {
  slug: string;
  weightName: string;
  weightValue: number;
  styleName: string;
  italic: boolean;
  fileStem: string;
  useCase: string;
}

export const FONT_WEIGHTS: FontStyleItem[] = [
  {
    slug: 'extralight',
    weightName: 'ExtraLight',
    weightValue: 200,
    styleName: 'KarawangSans ExtraLight',
    italic: false,
    fileStem: 'KarawangSans-ExtraLight',
    useCase: 'Hero display tipis & caption editorial berukuran besar',
  },
  {
    slug: 'extralight-italic',
    weightName: 'ExtraLight Italic',
    weightValue: 200,
    styleName: 'KarawangSans ExtraLight Italic',
    italic: true,
    fileStem: 'KarawangSans-ExtraLightItalic',
    useCase: 'Subjudul dekoratif & kutipan ringan',
  },
  {
    slug: 'light',
    weightName: 'Light',
    weightValue: 300,
    styleName: 'KarawangSans Light',
    italic: false,
    fileStem: 'KarawangSans-Light',
    useCase: 'Subheadline bersih & metrik angka besar',
  },
  {
    slug: 'light-italic',
    weightName: 'Light Italic',
    weightValue: 300,
    styleName: 'KarawangSans Light Italic',
    italic: true,
    fileStem: 'KarawangSans-LightItalic',
    useCase: 'Catatan samping & penekanan halus',
  },
  {
    slug: 'regular',
    weightName: 'Regular',
    weightValue: 400,
    styleName: 'KarawangSans Regular',
    italic: false,
    fileStem: 'KarawangSans-Regular',
    useCase: 'Body copy dokumentasi, dashboard, dan teks UI standar',
  },
  {
    slug: 'italic',
    weightName: 'Italic',
    weightValue: 400,
    styleName: 'KarawangSans Italic',
    italic: true,
    fileStem: 'KarawangSans-Italic',
    useCase: 'Penekanan paragraf, istilah teknis, dan blockquote',
  },
  {
    slug: 'medium',
    weightName: 'Medium',
    weightValue: 500,
    styleName: 'KarawangSans Medium',
    italic: false,
    fileStem: 'KarawangSans-Medium',
    useCase: 'Navigasi, label input form, dan tab bar',
  },
  {
    slug: 'medium-italic',
    weightName: 'Medium Italic',
    weightValue: 500,
    styleName: 'KarawangSans Medium Italic',
    italic: true,
    fileStem: 'KarawangSans-MediumItalic',
    useCase: 'Label status & sub-navigasi miring',
  },
  {
    slug: 'semibold',
    weightName: 'SemiBold',
    weightValue: 600,
    styleName: 'KarawangSans SemiBold',
    italic: false,
    fileStem: 'KarawangSans-SemiBold',
    useCase: 'Tombol CTA, judul card, dan section header',
  },
  {
    slug: 'semibold-italic',
    weightName: 'SemiBold Italic',
    weightValue: 600,
    styleName: 'KarawangSans SemiBold Italic',
    italic: true,
    fileStem: 'KarawangSans-SemiBoldItalic',
    useCase: 'Badge aksen & penekanan judul sekunder',
  },
  {
    slug: 'bold',
    weightName: 'Bold',
    weightValue: 700,
    styleName: 'KarawangSans Bold',
    italic: false,
    fileStem: 'KarawangSans-Bold',
    useCase: 'Heading H1–H2 & angka statistik utama',
  },
  {
    slug: 'bold-italic',
    weightName: 'Bold Italic',
    weightValue: 700,
    styleName: 'KarawangSans Bold Italic',
    italic: true,
    fileStem: 'KarawangSans-BoldItalic',
    useCase: 'Callout banner & highlight promosi komunitas',
  },
  {
    slug: 'extrabold',
    weightName: 'ExtraBold',
    weightValue: 800,
    styleName: 'KarawangSans ExtraBold',
    italic: false,
    fileStem: 'KarawangSans-ExtraBold',
    useCase: 'Display hero poster & angka monumental',
  },
  {
    slug: 'extrabold-italic',
    weightName: 'ExtraBold Italic',
    weightValue: 800,
    styleName: 'KarawangSans ExtraBold Italic',
    italic: true,
    fileStem: 'KarawangSans-ExtraBoldItalic',
    useCase: 'Headline dinamis bergaya industrial 45°',
  },
];

export const DEVELOPER_FEATURES = [
  {
    title: 'Sudut Chamfer Industrial 45°',
    badge: 'Karawang Signature',
    desc: 'Potongan chamfer 45° seragam di huruf kapital (A, B, D, E, F, G, H, I, K, L, M, N, P, R, T, V, W, X, Y, Z) dan huruf kecil (b, d, h, k, l, m, n, p, r, u, v, w, x, y, z).',
  },
  {
    title: 'Disambiguasi I / l / 1',
    badge: 'UI & Code Ready',
    desc: 'Huruf kapital I diberi serif palang dan huruf l kecil diberi ekor melengkung jelas agar kode, token API, dan ID tidak mudah tertukar.',
  },
  {
    title: '14 Styles + 3 Format Lengkap',
    badge: 'WOFF2 · TTF · OTF',
    desc: '7 ketebalan (200 ExtraLight sampai 800 ExtraBold) beserta versi Italic tersedia langsung untuk web (WOFF2 ~42 KB) dan desktop (OTF/TTF).',
  },
  {
    title: 'Lisensi Bebas SIL OFL 1.1',
    badge: 'Open Source',
    desc: 'Turunan resmi Plus Jakarta Sans dengan lisensi SIL Open Font License 1.1 — gratis untuk aplikasi personal, portofolio, maupun proyek komersial.',
  },
];

export const FAQ_ITEMS = [
  {
    q: 'Apa perbedaan KarawangSans dibanding Plus Jakarta Sans biasa?',
    a: 'KarawangSans memodifikasi geometri Plus Jakarta Sans dengan aksen sudut 45° chamfer khas manufaktur Karawang pada huruf sudut, plus huruf I berpalang dan l berekor agar karakter I, l, dan angka 1 mudah dibedakan saat membaca antarmuka developer.',
  },
  {
    q: 'Apakah bisa langsung load lewat CDN tanpa download manual?',
    a: 'Bisa. Kamu cukup tambahkan <link rel="stylesheet" href="https://font.karawangdev.com/fonts/css/karawang-sans.css" /> di <head> lalu gunakan font-family: "KarawangSans", sans-serif;. Header CORS sudah diizinkan untuk semua domain.',
  },
  {
    q: 'Format file apa saja yang tersedia untuk diunduh?',
    a: 'Seluruh 14 style tersedia dalam tiga format sekaligus: WOFF2 untuk web modern (~41–44 KB per bobot), TTF untuk kompatibilitas lintas OS/Android, dan OTF untuk desain grafis di Figma, Illustrator, atau macOS/Windows.',
  },
  {
    q: 'Apakah boleh dipakai untuk website klien atau produk komersial?',
    a: 'Boleh sepenuhnya selama mengikuti ketentuan SIL Open Font License 1.1 (file OFL.txt tersedia di repo). Kamu bebas menyertakan, mendistribusikan, dan memakainya di proyek gratis maupun berbayar.',
  },
];
