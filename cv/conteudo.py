"""O que o CV diz. Os dois geradores leem daqui.

`gerar-cv.py` faz a versao bonita, de duas colunas, para mandar a uma pessoa.
`gerar-cv-ats.py` faz a versao de coluna unica, para formulario que passa por
leitor automatico. Mudou o texto? Muda aqui, e os dois saem iguais.

Valor de venda, verba e margem da Lets Fly nao entram (decisao de 21/10/2026).
"""

NOME = "Olivia Kalicinski"
FAIXA = "GROWTH / CREATIVE / CRO"
LEMA = ["Strategy, creative", "and the systems", "that make them work."]

EMAIL = "olivia.kalicinski@gmail.com"
SITE = "olivia-kalicinski.vercel.app"
LINKEDIN = "linkedin.com/in/olivia-kalicinski"
LOCAL = "Rio de Janeiro, Brazil · GMT-3"
TELEFONE = "+55 21 98186-1134"
ARRANJO = ("Brazil-based contractor. Open to international remote "
           "opportunities.")

PERFIL = [
    "I launch DTC brands and run the channels that bring customers in: paid "
    "media, creators, lifecycle and conversion. I own the acquisition P&L and "
    "decide by unit economics, not by platform ROAS. And I build the system "
    "behind it, from the landing pages to the AI agents that carry most of "
    "the daily production.",
    "Before this: six years professionalising a family food business, where I "
    "built trade marketing from zero, led a team of 14 and put in the ERP; a "
    "marketing internship at L’Oréal; and four years as a working visual "
    "artist, which is where the eye comes from.",
]

CARGO = "Head of Growth"
EMPRESA = "Lets Fly / Comida de Dragão"
PERIODO = "Jan 2025 – present · Brazil"
RESUMO_CARGO = (
    "Launched the DTC brand of an insect-protein biotech (BSF treats and "
    "supplements for dogs and cats). Built and led a five-person team across "
    "paid media, creative, creators and CRM; own acquisition, CRO, retention "
    "and the Shopify storefront. The brand pitched on Shark Tank Brasil "
    "(season 11).")

# os quatro primeiros abrem a pagina 1 da versao bonita
RESULTADOS = [
    "Shifted the revenue mix: B2B fell from 87% of revenue (Jan–Apr 2025) as "
    "DTC and resale reached 67% (Jan–Apr 2026); B2C revenue grew more than "
    "tenfold between the two periods.",
    "Built a national customer base: 5,077 buyers in 598 municipalities "
    "across 26 states; 15.1% bought more than once.",
    "Built an in-house creator programme: 233 active partners across 25 "
    "Brazilian states.",
    "Run the lifecycle across email and WhatsApp: cart recovery at 11.9% and "
    "90-day cohort repurchase at 14.5%, two of the five numbers I am "
    "accountable for, alongside CAC and checkout close rate.",
    "Rebuilt a landing page: initiated-checkout rate rose from 2.1% to 5.1%, "
    "and average time on page from 3.1s to 12.2s.",
    "Found one ad driving 29 of 63 purchases on 13% of spend and fixed its "
    "landing page: weekly purchases rose from 34 to 40 and CPA fell 7% in a "
    "single week.",
    "Decide where the marketing budget is invested: replaced platform ROAS "
    "with contribution margin per landing page, so every page carries its own "
    "CAC ceiling drawn from its real ticket net of product cost, shipping, "
    "fees and tax, instead of from list price.",
    "Fixed measurement: purchase events firing before payment inflated ROAS "
    "by about 12% (250 orders), and Meta's cross-domain tracking identified "
    "only 57% of purchases. Both fixed in code.",
    "Designed and run an AI agent system for marketing operations: 16 "
    "scheduled monitors (spend, carts, links, product claims, accounts, "
    "attribution, creator pipeline) feeding one morning brief, plus more than "
    "90 custom agent skills that encode the brand's rules. Also build the "
    "brand's 20+ React/TypeScript pages, dashboards and GA4 tracking.",
]
CORTE_PAGINA_1 = 5      # quantos resultados cabem na pagina 1 da versao bonita

EXPERIENCIAS = [
    ("Visual Artist", "Independent", "Jan 2021 – Feb 2025",
     "Ceramics, photography and installation. Awarded for video at Festival "
     "do Minuto 2024 (Nano Minuto). Selected on full scholarship for a "
     "critical mentorship at Casa da Escada Colorida. Casero Art Residency; "
     "critical mentorships with André Penteado and Bruno Miguel. Exhibitions "
     "at Casa da Escada Colorida and EAV Parque Lage, plus commissioned "
     "photography and video."),
    ("Project & Marketing Manager", "Sítio Solidão", "Apr 2015 – May 2021",
     "Professionalised a family food business. Created the trade marketing "
     "department from scratch and hired and trained a team of 14. Ran PR "
     "in-house and earned national coverage, including Globo Rural and O "
     "Globo magazine; the cheeses won Maravilhas Gastronômicas do Rio de "
     "Janeiro twice, in 2015 and 2016. Implemented the ERP and automated "
     "manual routines years before AI tooling, cutting the work the team "
     "repeated every week. Managed key retail accounts including Zona Sul "
     "and Hortifruti."),
    ("Trainee / Recruitment & Commercial", "Airswift", "Feb 2014 – Mar 2015",
     "Recruitment and client-facing commercial work. Training in Houston "
     "with international teams."),
    ("DMI Intern / Garnier", "L’Oréal", "Oct 2012 – Apr 2013",
     "Global beauty brand. Skincare and deodorant product concepts, "
     "packaging and campaign briefs, market analysis and consumer "
     "research."),
]

CAPACIDADES = [
    ("AI & automation", ["Scheduled agents · Claude Code",
                         "Reusable skills & workflows",
                         "Human-in-the-loop controls"]),
    ("Growth", ["Lifecycle & retention", "CRO & landing pages",
                "Paid media: Meta, Google, TikTok",
                "Creator & affiliate programmes",
                "Segmentation & A/B testing"]),
    ("Data & build", ["Attribution · LTV · cohorts",
                      "GA4 · UTMs · SQL · dashboards",
                      "Shopify · React · TypeScript · Git"]),
]

FORMACAO = [
    ("PUC-Rio / 2016", "Postgraduate, Governance in Family Businesses"),
    ("Ibmec / 2010 – 2013", "Bachelor of Business Administration"),
    ("Art & development",
     "Parque Lage; Casero residency; critical mentorship with Ana Elisa "
     "Lizidia on full scholarship, and with André Penteado and Bruno "
     "Miguel."),
]

IDIOMAS = [("Portuguese", "native"), ("English", "full professional"),
           ("German", "intermediate"), ("Spanish", "elementary")]
