from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf"
FONT_DIR = Path("/usr/share/fonts/truetype/liberation")
if not FONT_DIR.exists():
    FONT_DIR = Path("/usr/share/fonts/liberation")
pdfmetrics.registerFont(TTFont("Liberation", str(FONT_DIR / "LiberationSerif-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Liberation-Bold", str(FONT_DIR / "LiberationSerif-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Liberation-Italic", str(FONT_DIR / "LiberationSerif-Italic.ttf")))
pdfmetrics.registerFontFamily("Liberation", normal="Liberation", bold="Liberation-Bold", italic="Liberation-Italic")

LINK_COLOR = "#1a4b8c"
BASE = dict(fontName="Liberation", fontSize=8.85, leading=10.5, textColor=colors.black)
STYLES = {
    "name": ParagraphStyle("name", **{**BASE, "fontName": "Liberation-Bold", "fontSize": 17.0, "leading": 20}, alignment=TA_CENTER, spaceAfter=1.5),
    "role": ParagraphStyle("role", **{**BASE, "fontSize": 9.2, "leading": 11}, alignment=TA_CENTER, spaceAfter=1.5),
    "contact": ParagraphStyle("contact", **{**BASE, "fontSize": 8.4, "leading": 10}, alignment=TA_CENTER, spaceAfter=3.5),
    "section": ParagraphStyle("section", **{**BASE, "fontName": "Liberation-Bold", "fontSize": 9.2, "leading": 10.6}, spaceBefore=4.5, spaceAfter=1.5, keepWithNext=True),
    "job": ParagraphStyle("job", **{**BASE, "fontName": "Liberation-Bold"}, spaceBefore=2.2, spaceAfter=0.5, keepWithNext=True),
    "meta": ParagraphStyle("meta", **{**BASE, "fontName": "Liberation-Italic", "fontSize": 8.6, "leading": 10}, spaceAfter=1.2, keepWithNext=True),
    "right": ParagraphStyle("right", **BASE, alignment=TA_RIGHT),
    "body": ParagraphStyle("body", **BASE, spaceAfter=1.4),
    "bullet": ParagraphStyle("bullet", **BASE, leftIndent=10, spaceAfter=1.1),
}


def link(url, label):
    return f"<link href='{url}' color='{LINK_COLOR}'>{label}</link>"


def blocks(locale):
    if locale == "es":
        return [
            ("name", "ARNIE CALDERÓN"),
            ("role", "Desarrollador Android &amp; Mobile | Kotlin · Jetpack Compose · React Native · TypeScript · Firebase"),
            (
                "contact",
                f"Lima, Perú · Teléfono/WhatsApp: +51 918 793 956 · arniecalderonayala@gmail.com<br/>"
                f"{link('https://arcay.dev', 'arcay.dev')} · "
                f"{link('https://github.com/Arcay322', 'github.com/Arcay322')} · "
                f"{link('https://linkedin.com/in/arniecalderonayala', 'linkedin.com/in/arniecalderonayala')}",
            ),
            ("section", "PERFIL PROFESIONAL"),
            (
                "body",
                "Desarrollador Android y Mobile con base sólida Full-Stack, experiencia construyendo apps en <b>Kotlin + Jetpack Compose</b> y <b>React Native (Android/iOS)</b> conectadas a backends <b>Firebase, Node.js y Python/Django</b>. "
                "Desarrollé <b>Ventify POS Mobile</b> (sincronización offline-first e impresión Bluetooth ESC/POS) para un SaaS en producción, migré la lógica de la app Android Kotlin de <b>IMPREX EUROPE (España)</b> a web sobre su backend Django/SAP y mantengo <b>CashFlow</b>, una app Android nativa de finanzas con Room, WorkManager y agente de IA. "
                "Próximo a egresar de Ingeniería de Software en la UTP (Dic. 2026), con disponibilidad completa inmediata.",
            ),
            ("section", "EXPERIENCIA PROFESIONAL"),
            ("company", "Ventify — App Móvil POS &amp; SaaS", "Perú"),
            ("meta", "Desarrollador Mobile &amp; Full-Stack · Octubre 2024 – Actualidad"),
            ("bullet", "Evolucioné el ecosistema POS <b>Ventify</b> en un SaaS multisucursal utilizado por <b>tres clientes</b> con más de <b>S/ 5,5 millones en ventas registradas</b>, desarrollando la plataforma web y <b>Ventify POS Mobile v2.0</b> para Android."),
            ("bullet", "Construí <b>Ventify POS Mobile</b> con <b>React Native 0.76 + Expo SDK 52 (New Architecture: Fabric, JSI/TurboModules y Hermes, Android SDK 35)</b> con listas recicladas (<code>FlashList</code>) optimizadas para catálogos de +10,000 SKUs en equipos de gama media/baja."),
            ("bullet", "Implementé <b>arquitectura offline-first</b> con cola local idempotente, detección de conectividad (<code>NetInfo</code>), deduplicación y transacciones atómicas en <b>Firestore</b> (<code>runTransaction</code>) para cuadrar caja (Cierre Z) y Kardex."),
            ("bullet", "Integré escáner de códigos de barras por hardware (<code>CameraView</code> para EAN-13/Code-128/QR con vibración háptica) e <b>impresión térmica Bluetooth ESC/POS (58mm/80mm)</b> con corte automático, apertura de gaveta, QR tributario y tickets PDF por WhatsApp."),
            ("bullet", "Integré <b>Venty</b>, asistente de IA con Firebase Genkit y modelos Gemini/DeepSeek sujeto a control de roles y permisos (RBAC)."),
            ("company", "IMPREX EUROPE S.L.", "Remoto, España"),
            ("meta", "Desarrollador Frontend &amp; Migración desde Android (Kotlin) · Septiembre 2025 – Septiembre 2026"),
            ("bullet", "Analicé la arquitectura, reglas de negocio y flujos de la <b>app móvil Android nativa en Kotlin</b> de un distribuidor omnicanal B2B con <b>+12.000 puntos de venta</b> y marcas globales para migrarlos al cliente web (<b>React + Vite</b>), compartiendo el backend <b>Python/Django</b>."),
            ("bullet", "Implementé la simulación y creación de pedidos en <b>SAP</b> mediante APIs REST, generación de XML, validaciones de negocio y manejo estructurado de respuestas y errores del ERP."),
            ("bullet", "Integré el catálogo de <b>Sales Layer</b> (búsqueda, filtros y paginación), importación masiva desde Excel y el módulo de visitas comerciales con calendario, rutas, geolocalización y formularios dinámicos."),
            ("bullet", "Optimicé el consumo de APIs mediante peticiones en lote y eliminación de llamadas duplicadas; añadí pruebas automatizadas de formularios, visitas y payloads SAP en repositorio compartido con el equipo."),
            ("section", "PROYECTOS MOBILE Y FULL-STACK DESTACADOS"),
            ("company", "CashFlow (App Android Nativa + Agente IA) | Kotlin, Jetpack Compose, Room, WorkManager", link("https://github.com/Arcay322/CashFlow", "github.com/Arcay322/CashFlow")),
            ("body", "App Android nativa de finanzas personales desarrollada y evolucionada durante ~3 años con <b>Kotlin, Jetpack Compose, Material 3 y Navigation Compose</b>. Incluye persistencia local con <b>Room + KSP</b>, tareas en segundo plano con <b>WorkManager</b>, gráficos interactivos (<code>MPAndroidChart</code>), exportación a <b>PDF y Excel (Apache POI)</b> y un <b>agente de IA</b> integrado recientemente."),
            ("company", "Arcay3Dlabs | Next.js, TypeScript, Firebase, Tailwind CSS, shadcn/ui", link("https://arcay3dlabs.com/", "arcay3dlabs.com")),
            ("body", "Plataforma e-commerce en producción para impresión 3D con carrito, checkout por WhatsApp, cotizador con subida de archivos STL/OBJ y panel administrativo CRUD."),
            ("company", "Sumaq Uywa | React, TypeScript, Node.js, Express, PostgreSQL", link("https://github.com/Arcay322/Sumaq_Uywa", "github.com/Arcay322/Sumaq_Uywa")),
            ("body", "Sistema full-stack de gestión ganadera con API REST en Node.js/Express, modelo relacional en PostgreSQL y dashboard operativo."),
            ("section", "HABILIDADES TÉCNICAS"),
            ("body", "<b>Android y Mobile:</b> Kotlin, Jetpack Compose, Material 3, Android SDK, Coroutines/Flow, MVVM, Room (SQLite/DAO), KSP, Navigation Compose, WorkManager, React Native, Expo (Fabric/Hermes), Bluetooth ESC/POS, offline-first."),
            ("body", "<b>Backend, APIs y Datos:</b> Firebase/Firestore (NoSQL), PostgreSQL (SQL), Node.js, Express, Python, Django REST Framework, APIs REST, SAP/XML, Sales Layer."),
            ("body", "<b>Web, Pruebas e IA:</b> React, Next.js, TypeScript, Git, GitHub, CI/CD, Linux, Docker, Scrum/Agile, JUnit, Espresso, Vitest, Playwright, Firebase Genkit, LLMs (Gemini/DeepSeek) y agentes con herramientas."),
            ("section", "EDUCACIÓN E IDIOMAS"),
            ("body", "<b>Ingeniería de Software | Universidad Tecnológica del Perú (UTP)</b> — 2022 – Diciembre 2026 (egreso previsto) · Lima, Perú"),
            ("body", "<b>Español:</b> nativo. <b>Inglés:</b> intermedio (B1) — lectura técnica fluida y comunicación en equipo."),
        ]
    return [
        ("name", "ARNIE CALDERÓN"),
        ("role", "Android &amp; Mobile Developer | Kotlin · Jetpack Compose · React Native · TypeScript · Firebase"),
        (
            "contact",
            f"Lima, Peru · Phone/WhatsApp: +51 918 793 956 · arniecalderonayala@gmail.com<br/>"
            f"{link('https://arcay.dev', 'arcay.dev')} · "
            f"{link('https://github.com/Arcay322', 'github.com/Arcay322')} · "
            f"{link('https://linkedin.com/in/arniecalderonayala', 'linkedin.com/in/arniecalderonayala')}",
        ),
        ("section", "PROFESSIONAL SUMMARY"),
        (
            "body",
            "Android and Mobile Developer with a strong Full-Stack background, experienced in building native <b>Kotlin + Jetpack Compose</b> and <b>React Native (Android/iOS)</b> apps connected to <b>Firebase, Node.js, and Python/Django</b> backends. "
            "Built <b>Ventify POS Mobile</b> (offline-first sync and Bluetooth ESC/POS thermal printing) for a production SaaS, migrated workflows from <b>IMPREX EUROPE's (Spain) native Kotlin Android app</b> to the web over a shared Django/SAP backend, and maintain <b>CashFlow</b>, a native Android finance app with Room, WorkManager, and an AI agent. "
            "Graduating in Software Engineering at UTP (Dec. 2026), available immediately for full-time roles.",
        ),
        ("section", "PROFESSIONAL EXPERIENCE"),
        ("company", "Ventify — Mobile POS &amp; SaaS", "Peru"),
        ("meta", "Mobile &amp; Full-Stack Developer · October 2024 – Present"),
        ("bullet", "Evolved the <b>Ventify</b> POS ecosystem into a multi-branch SaaS used by <b>three clients</b> with over <b>PEN 5.5 million in recorded sales</b>, building both the web platform and <b>Ventify POS Mobile v2.0</b> for Android."),
        ("bullet", "Built <b>Ventify POS Mobile</b> with <b>React Native 0.76 + Expo SDK 52 (New Architecture: Fabric, JSI/TurboModules, Hermes, Android SDK 35)</b> featuring recycled lists (<code>FlashList</code>) optimized for 10,000+ SKU catalogs on mid/low-end devices."),
        ("bullet", "Implemented <b>offline-first architecture</b> with an idempotent local queue, network detection (<code>NetInfo</code>), deduplication, and atomic <b>Firestore</b> transactions (<code>runTransaction</code>) for consistent Z-close cash registers and Kardex inventory."),
        ("bullet", "Integrated hardware barcode scanning (<code>CameraView</code> for EAN-13/Code-128/QR with haptics) and <b>Bluetooth ESC/POS thermal printing (58mm/80mm)</b> with auto-cut, cash drawer trigger, tax QR codes, and WhatsApp PDF receipts."),
        ("bullet", "Integrated <b>Venty</b>, an AI assistant powered by Firebase Genkit and Gemini/DeepSeek models with role-based access control (RBAC)."),
        ("company", "IMPREX EUROPE S.L.", "Remote, Spain"),
        ("meta", "Frontend Developer &amp; Android (Kotlin) Workflow Migration · September 2025 – September 2026"),
        ("bullet", "Analyzed the architecture, business rules, and workflows of the <b>native Kotlin Android app</b> for an omnichannel B2B distributor covering <b>12,000+ points of sale</b> and global brands, migrating them to the web platform (<b>React + Vite</b>) over a shared <b>Python/Django</b> backend."),
        ("bullet", "Implemented <b>SAP</b> order simulation and creation via REST APIs, XML payload generation, business validations, and structured ERP error handling."),
        ("bullet", "Integrated the <b>Sales Layer</b> catalog (search, filtering, pagination), bulk Excel imports, and the sales visits module with calendar, routes, geolocation, and dynamic forms."),
        ("bullet", "Optimized API consumption through batch requests and duplicate-call elimination; added automated tests for forms, visits, and SAP payloads in a shared team repository."),
        ("section", "SELECTED MOBILE &amp; FULL-STACK PROJECTS"),
        ("company", "CashFlow (Native Android App + AI Agent) | Kotlin, Jetpack Compose, Room, WorkManager", link("https://github.com/Arcay322/CashFlow", "github.com/Arcay322/CashFlow")),
        ("body", "Native Android personal finance app built and evolved over ~3 years with <b>Kotlin, Jetpack Compose, Material 3, and Navigation Compose</b>. Features local persistence with <b>Room + KSP</b>, background jobs via <b>WorkManager</b>, interactive charts (<code>MPAndroidChart</code>), <b>PDF and Excel (Apache POI)</b> exports, and a recently integrated <b>AI agent</b>."),
        ("company", "Arcay3Dlabs | Next.js, TypeScript, Firebase, Tailwind CSS, shadcn/ui", link("https://arcay3dlabs.com/", "arcay3dlabs.com")),
        ("body", "Production 3D printing e-commerce platform with WhatsApp checkout, custom STL/OBJ quote uploads, and a Firebase admin panel."),
        ("company", "Sumaq Uywa | React, TypeScript, Node.js, Express, PostgreSQL", link("https://github.com/Arcay322/Sumaq_Uywa", "github.com/Arcay322/Sumaq_Uywa")),
        ("body", "Full-stack livestock management system with a Node.js/Express REST API, relational PostgreSQL schema, and operational dashboard."),
        ("section", "TECHNICAL SKILLS"),
        ("body", "<b>Android &amp; Mobile:</b> Kotlin, Jetpack Compose, Material 3, Android SDK, Coroutines/Flow, MVVM, Room (SQLite/DAO), KSP, Navigation Compose, WorkManager, React Native, Expo (Fabric/Hermes), Bluetooth ESC/POS, offline-first."),
        ("body", "<b>Backend, APIs &amp; Data:</b> Firebase/Firestore (NoSQL), PostgreSQL (SQL), Node.js, Express, Python, Django REST Framework, REST APIs, SAP/XML, Sales Layer."),
        ("body", "<b>Web, Testing &amp; AI:</b> React, Next.js, TypeScript, Git, GitHub, CI/CD, Linux, Docker, Scrum/Agile, JUnit, Espresso, Vitest, Playwright, Firebase Genkit, LLMs (Gemini/DeepSeek), and tool-using agents."),
        ("section", "EDUCATION AND LANGUAGES"),
        ("body", "<b>Software Engineering | Universidad Tecnológica del Perú (UTP)</b> — 2022 – December 2026 (expected graduation) · Lima, Peru"),
        ("body", "<b>Spanish:</b> native. <b>English:</b> intermediate (B1) — fluent technical reading and team communication."),
    ]


def make_pdf(locale):
    output = OUT / f"Arnie_Calderon_Android_{locale.upper()}.pdf"
    story = []
    for item in blocks(locale):
        kind, text, *extra = item
        if kind == "section":
            story.extend([Paragraph(text, STYLES[kind]), HRFlowable(width="100%", thickness=0.5, color=colors.black, spaceAfter=3)])
        elif kind == "company":
            row = Table([[Paragraph(text, STYLES["job"]), Paragraph(extra[0], STYLES["right"])]], colWidths=[370, 150])
            row.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0), ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
            row.keepWithNext = True
            story.append(row)
        elif kind == "bullet":
            story.append(Paragraph(text, STYLES[kind], bulletText="•"))
        else:
            story.append(Paragraph(text, STYLES[kind]))
    SimpleDocTemplate(str(output), pagesize=A4, leftMargin=38, rightMargin=38, topMargin=26, bottomMargin=24, title=f"Arnie Calderón - Android CV ({locale.upper()})", author="Arnie Calderón").build(story)
    return output


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for language in ("es", "en"):
        print(make_pdf(language))
