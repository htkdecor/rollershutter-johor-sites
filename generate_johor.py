from datetime import date
import os
import urllib.parse

# ==========================================
# 1. Johor Subdomain 核心配置
# ==========================================
DOMAIN = "https://rollershutterjohor.htkdecor.com.my"
OUTPUT_DIR = "dist_johor"
PHONE_DISPLAY = "017-431 5233"
PHONE_TEL = "0174315233"
WA_NUMBER = "60174315233"
PRICE_FROM = "RM 26.00 / ft²"
BRAND_NAME = "HTK Pintu Shutter Johor"
TODAY_STR = date.today().isoformat()

FAVICON_DATA_URI = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='32' rx='6' fill='%23d97706'/%3E"
    "%3Ctext x='16' y='22' text-anchor='middle' fill='%23ffffff' "
    "font-family='Arial,sans-serif' font-size='18' font-weight='bold'%3EH%3C/text%3E%3C/svg%3E"
)

# ==========================================
# 2. Johor 全地区列表（共 60 个）
# ==========================================
regions_data = [
    ("ayer-baloi", "Ayer Baloi"),
    ("ayer-hitam", "Ayer Hitam"),
    ("bakri", "Bakri"),
    ("batu-anam", "Batu Anam"),
    ("batu-pahat", "Batu Pahat"),
    ("bekok", "Bekok"),
    ("benut", "Benut"),
    ("bukit-gambir", "Bukit Gambir"),
    ("bukit-kangkar", "Bukit Kangkar"),
    ("bukit-pasir", "Bukit Pasir"),
    ("bukit-serampang", "Bukit Serampang"),
    ("buloh-kasap", "Buloh Kasap"),
    ("chaah", "Chaah"),
    ("endau", "Endau"),
    ("gelang-patah", "Gelang Patah"),
    ("gerisek", "Gerisek"),
    ("gugusan-taib-andak", "Gugusan Taib Andak"),
    ("iskandar-puteri", "Iskandar Puteri"),
    ("jementah", "Jementah"),
    ("johor-bahru", "Johor Bahru"),
    ("kahang", "Kahang"),
    ("kluang", "Kluang"),
    ("kota-tinggi", "Kota Tinggi"),
    ("kukup", "Kukup"),
    ("kulai", "Kulai"),
    ("labis", "Labis"),
    ("layang-layang", "Layang-Layang"),
    ("masai", "Masai"),
    ("mersing", "Mersing"),
    ("muar", "Muar"),
    ("nusajaya", "Nusajaya"),
    ("pagoh", "Pagoh"),
    ("paloh", "Paloh"),
    ("panchor", "Panchor"),
    ("parit-jawa", "Parit Jawa"),
    ("parit-raja", "Parit Raja"),
    ("parit-sulong", "Parit Sulong"),
    ("pasir-gudang", "Pasir Gudang"),
    ("pekan-nanas", "Pekan Nanas"),
    ("pengerang", "Pengerang"),
    ("permas-jaya", "Permas Jaya"),
    ("plentong", "Plentong"),
    ("pontian", "Pontian"),
    ("rengam", "Rengam"),
    ("rengit", "Rengit"),
    ("segamat", "Segamat"),
    ("semerah", "Semerah"),
    ("senai", "Senai"),
    ("senggarang", "Senggarang"),
    ("seri-gading", "Seri Gading"),
    ("seri-medan", "Seri Medan"),
    ("simpang-rengam", "Simpang Rengam"),
    ("skudai", "Skudai"),
    ("sungai-mati", "Sungai Mati"),
    ("tampoi", "Tampoi"),
    ("tangkak", "Tangkak"),
    ("tebrau", "Tebrau"),
    ("ulu-sungai-johor", "Ulu Sungai Johor"),
    ("ulu-tiram", "Ulu Tiram"),
    ("yong-peng", "Yong Peng"),
]

# ==========================================
# 3. 柔佛地理生活圈映射
# ==========================================
nearby_map = {
    "johor-bahru": ["tebrau", "tampoi", "permas-jaya", "skudai", "iskandar-puteri", "plentong"],
    "tebrau": ["johor-bahru", "ulu-tiram", "plentong", "tampoi", "permas-jaya", "masai"],
    "skudai": ["tampoi", "iskandar-puteri", "gelang-patah", "senai", "johor-bahru", "pekan-nanas"],
    "tampoi": ["skudai", "johor-bahru", "tebrau", "iskandar-puteri", "senai", "permas-jaya"],
    "permas-jaya": ["plentong", "masai", "pasir-gudang", "johor-bahru", "tebrau", "ulu-tiram"],
    "plentong": ["permas-jaya", "masai", "tebrau", "pasir-gudang", "johor-bahru", "ulu-tiram"],
    "masai": ["pasir-gudang", "permas-jaya", "plentong", "ulu-tiram", "tebrau", "kota-tinggi"],
    "pasir-gudang": ["masai", "permas-jaya", "plentong", "ulu-tiram", "kota-tinggi", "pengerang"],
    "ulu-tiram": ["tebrau", "kota-tinggi", "masai", "plentong", "pasir-gudang", "johor-bahru"],
    "iskandar-puteri": ["nusajaya", "gelang-patah", "skudai", "tampoi", "johor-bahru", "pekan-nanas"],
    "nusajaya": ["iskandar-puteri", "gelang-patah", "skudai", "tampoi", "pekan-nanas", "johor-bahru"],
    "gelang-patah": ["iskandar-puteri", "nusajaya", "skudai", "pekan-nanas", "pontian", "tampoi"],
    "senai": ["kulai", "skudai", "gugusan-taib-andak", "tampoi", "pekan-nanas", "simpang-rengam"],
    "kulai": ["senai", "gugusan-taib-andak", "skudai", "simpang-rengam", "pekan-nanas", "layang-layang"],
    "gugusan-taib-andak": ["kulai", "senai", "kota-tinggi", "ulu-tiram", "layang-layang", "simpang-rengam"],
    "kota-tinggi": ["ulu-tiram", "ulu-sungai-johor", "pasir-gudang", "pengerang", "mersing", "gugusan-taib-andak"],
    "ulu-sungai-johor": ["kota-tinggi", "ulu-tiram", "pengerang", "pasir-gudang", "masai", "mersing"],
    "pengerang": ["kota-tinggi", "pasir-gudang", "masai", "ulu-sungai-johor", "mersing", "ulu-tiram"],
    "mersing": ["endau", "kahang", "kota-tinggi", "kluang", "ulu-sungai-johor", "pengerang"],
    "endau": ["mersing", "kahang", "kluang", "kota-tinggi", "paloh", "labis"],
    "pontian": ["pekan-nanas", "kukup", "ayer-baloi", "benut", "gelang-patah", "rengit"],
    "pekan-nanas": ["pontian", "gelang-patah", "skudai", "iskandar-puteri", "kulai", "kukup"],
    "kukup": ["pontian", "pekan-nanas", "ayer-baloi", "gelang-patah", "benut", "iskandar-puteri"],
    "ayer-baloi": ["pontian", "benut", "rengit", "simpang-rengam", "pekan-nanas", "kukup"],
    "benut": ["ayer-baloi", "rengit", "simpang-rengam", "pontian", "senggarang", "batu-pahat"],
    "batu-pahat": ["seri-gading", "parit-raja", "parit-sulong", "semerah", "senggarang", "yong-peng"],
    "seri-gading": ["batu-pahat", "parit-raja", "ayer-hitam", "senggarang", "yong-peng", "parit-sulong"],
    "parit-raja": ["ayer-hitam", "seri-gading", "batu-pahat", "yong-peng", "kluang", "simpang-rengam"],
    "parit-sulong": ["batu-pahat", "seri-medan", "yong-peng", "semerah", "parit-jawa", "pagoh"],
    "seri-medan": ["parit-sulong", "yong-peng", "batu-pahat", "parit-raja", "chaah", "pagoh"],
    "semerah": ["batu-pahat", "parit-jawa", "parit-sulong", "muar", "senggarang", "seri-gading"],
    "senggarang": ["batu-pahat", "rengit", "benut", "seri-gading", "parit-raja", "ayer-baloi"],
    "rengit": ["senggarang", "benut", "ayer-baloi", "batu-pahat", "simpang-rengam", "pontian"],
    "kluang": ["ayer-hitam", "rengam", "paloh", "kahang", "simpang-rengam", "yong-peng"],
    "ayer-hitam": ["parit-raja", "yong-peng", "kluang", "simpang-rengam", "seri-gading", "batu-pahat"],
    "yong-peng": ["ayer-hitam", "chaah", "parit-sulong", "seri-medan", "kluang", "labis"],
    "simpang-rengam": ["rengam", "layang-layang", "ayer-hitam", "kluang", "benut", "kulai"],
    "rengam": ["kluang", "simpang-rengam", "layang-layang", "ayer-hitam", "paloh", "kahang"],
    "layang-layang": ["simpang-rengam", "rengam", "kulai", "kluang", "gugusan-taib-andak", "senai"],
    "paloh": ["kluang", "chaah", "bekok", "kahang", "yong-peng", "labis"],
    "kahang": ["kluang", "mersing", "endau", "paloh", "rengam", "kota-tinggi"],
    "muar": ["bakri", "parit-jawa", "bukit-pasir", "sungai-mati", "tangkak", "pagoh"],
    "bakri": ["muar", "bukit-pasir", "parit-jawa", "pagoh", "panchor", "semerah"],
    "parit-jawa": ["muar", "semerah", "bakri", "bukit-pasir", "batu-pahat", "parit-sulong"],
    "bukit-pasir": ["muar", "bakri", "pagoh", "panchor", "sungai-mati", "bukit-gambir"],
    "pagoh": ["panchor", "bukit-pasir", "bukit-gambir", "gerisek", "muar", "yong-peng"],
    "panchor": ["pagoh", "gerisek", "bukit-gambir", "bukit-pasir", "bukit-serampang", "muar"],
    "gerisek": ["bukit-gambir", "panchor", "pagoh", "bukit-serampang", "tangkak", "sungai-mati"],
    "tangkak": ["sungai-mati", "bukit-kangkar", "bukit-gambir", "jementah", "muar", "segamat"],
    "sungai-mati": ["tangkak", "bukit-kangkar", "muar", "bukit-gambir", "bukit-pasir", "gerisek"],
    "bukit-kangkar": ["sungai-mati", "tangkak", "bukit-gambir", "muar", "gerisek", "bukit-pasir"],
    "bukit-gambir": ["gerisek", "tangkak", "bukit-serampang", "pagoh", "panchor", "sungai-mati"],
    "bukit-serampang": ["bukit-gambir", "gerisek", "jementah", "pagoh", "segamat", "tangkak"],
    "segamat": ["buloh-kasap", "jementah", "batu-anam", "labis", "chaah", "bukit-serampang"],
    "buloh-kasap": ["segamat", "batu-anam", "jementah", "labis", "chaah", "bekok"],
    "batu-anam": ["buloh-kasap", "segamat", "jementah", "labis", "tangkak", "chaah"],
    "jementah": ["segamat", "tangkak", "bukit-serampang", "buloh-kasap", "batu-anam", "bukit-gambir"],
    "labis": ["chaah", "bekok", "segamat", "yong-peng", "paloh", "buloh-kasap"],
    "chaah": ["labis", "yong-peng", "bekok", "paloh", "segamat", "seri-medan"],
    "bekok": ["labis", "chaah", "paloh", "segamat", "yong-peng", "kluang"],
}

# ==========================================
# 4. 柔佛著名商圈地标与工业枢纽映射
# ==========================================
landmarks_map = {
    "johor-bahru": ["Komtar JBCC", "KSL City Mall"],
    "tebrau": ["IKEA Tebrau & Toppen", "AEON Mall Tebrau City"],
    "skudai": ["Paradigm Mall JB", "Sutera Mall"],
    "tampoi": ["Angsana Johor Bahru Mall", "Tampoi Industrial Park"],
    "permas-jaya": ["AEON Mall Permas Jaya", "Permas Jaya commercial hub"],
    "plentong": ["Lotus's Plentong", "Plentong Industrial Park"],
    "masai": ["Today's Mall Ulu Tiram", "Masai commercial & industrial rows"],
    "pasir-gudang": ["Johor Port", "Pasir Gudang Industrial Estate"],
    "ulu-tiram": ["Today's Mall", "Desa Cemerlang Industrial Park"],
    "iskandar-puteri": ["Mall of Medini", "Eco Botanic commercial hub"],
    "nusajaya": ["SiLC Industrial Park", "Kota Iskandar"],
    "gelang-patah": ["GP Sentral", "Nusajaya Tech Park"],
    "senai": ["Senai International Airport", "Senai Industrial Park"],
    "kulai": ["IOI Mall Kulai", "Johor Premium Outlets (JPO)"],
    "kota-tinggi": ["Heritage Mall Kota Tinggi", "Kota Tinggi commercial centre"],
    "pengerang": ["Pengerang Integrated Complex (RAPID)", "Sungai Rengit commercial area"],
    "mersing": ["Mersing Harbour Centre", "Mersing town commercial rows"],
    "pontian": ["Pontian town commercial hub", "Kukup industrial & jetty rows"],
    "pekan-nanas": ["Pekan Nanas Industrial Area", "Pontian-Skudai commercial corridor"],
    "batu-pahat": ["Batu Pahat Mall", "Square One Shopping Mall"],
    "parit-raja": ["UTHM commercial hub", "Parit Raja Industrial Estate"],
    "ayer-hitam": ["Ayer Hitam Toll Plaza commercial rows", "Kluang-Batu Pahat corridor"],
    "yong-peng": ["Yong Peng town commercial rows", "Yong Peng Industrial Area"],
    "kluang": ["Kluang Mall", "Kluang Parade"],
    "simpang-rengam": ["Simpang Rengam town hub", "Machap-Simpang Rengam industrial rows"],
    "muar": ["Wetex Parade", "Muar Trade Centre & Tanjung Agas Industrial Area"],
    "bakri": ["Bakri Industrial Area", "Muar commercial rows"],
    "tangkak": ["Tangkak Textile Hub", "Tangkak Industrial Estate"],
    "bukit-gambir": ["Bukit Gambir commercial centre", "Tangkak-Muar corridor"],
    "segamat": ["1 Segamat Mall", "Segamat Industrial Area"],
    "labis": ["Labis town commercial rows", "Segamat-Yong Peng corridor"],
}

# ==========================================
# 5. 重点城市与工业重镇高权重 SEO 定制内容
# ==========================================
SEO_PROFILES = {
    "johor-bahru": {
        "title": f"Roller Shutter Johor Bahru (JB) | Installation & Urgent Repair (From {PRICE_FROM})",
        "description": f"Trusted roller shutter specialist in Johor Bahru (JB). New shopfront & industrial installation from {PRICE_FROM}, broken spring repair & quiet motor upgrade. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Johor Bahru (JB)",
        "lead": "Fast on-site roller shutter installation, quiet motorized upgrades, and urgent breakdown repairs for shoplots, malls, and commercial premises across <strong>Johor Bahru</strong>.",
        "body": (
            "Across bustling Johor Bahru commercial hubs—from Pelangi and Sentosa to JB City Centre and Larkin—shops operate late hours and depend on smooth, reliable shutters. "
            "Whether your shopfront shutter is jammed halfway, a torsion spring has snapped, or you want a quiet remote-controlled motor upgrade, "
            "our JB team provides rapid on-site inspection and clean workmanship."
        ),
        "coverage_title": "Johor Bahru Commercial &amp; Industrial Coverage",
        "coverage_items": [
            "<strong>JB City &amp; Popular Commercial Rows:</strong> Taman Pelangi, Taman Sentosa, Larkin, Danga Bay &amp; JB Town shoplots",
            "<strong>Industrial &amp; Workshop Zones:</strong> Larkin Industrial Area, Kempas &amp; surrounding logistics units",
            "<strong>Complete Shutter Solutions:</strong> New galvanized/aluminium shutters from RM 26.00/ft², spring replacement &amp; motor servicing"
        ],
        "faqs": [
            (
                "How much does a new roller shutter cost in Johor Bahru?",
                f"New roller shutter installation in Johor Bahru starts from {PRICE_FROM}, depending on width and height, slat thickness, material (GI or Aluminium), and manual or motorized setup."
            ),
            (
                "Can you fix a stuck roller shutter or broken spring in JB on the same day?",
                "Yes. We prioritize urgent stuck-shutter emergencies for retail shops, F&B outlets, and workshops across Johor Bahru so you can open or secure your premises safely."
            ),
            (
                "Do you upgrade manual shutters to motorized remote control in JB?",
                "Yes. If your existing shutter curtain and guide tracks are still structurally sound, we can retrofit a heavy-duty or quiet roller shutter motor with remote controls."
            )
        ]
    },
    "pasir-gudang": {
        "title": f"Roller Shutter Pasir Gudang | Heavy-Duty Industrial & Repair (From {PRICE_FROM})",
        "description": f"Heavy-duty industrial & commercial roller shutter installation (from {PRICE_FROM}), anti-rust shutters & urgent motor repair in Pasir Gudang. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Pasir Gudang",
        "lead": "Heavy-duty industrial roller shutters, corrosion-resistant materials, and fast motor breakdown repairs for factories, warehouses, and shoplots in <strong>Pasir Gudang</strong>.",
        "body": (
            "Operating near Johor Port and coastal industrial estates exposes roller shutters in Pasir Gudang to high humidity, salt air, and heavy daily loading cycles. "
            "We supply durable galvanized and anti-rust aluminium shutters, wind-lock slats, and high-torque industrial motors built to withstand demanding factory and warehouse environments."
        ),
        "coverage_title": "Pasir Gudang Industrial &amp; Port Coverage",
        "coverage_items": [
            "<strong>Heavy Industrial &amp; Port Zones:</strong> Pasir Gudang Industrial Estate, Johor Port logistics hubs, Tanjung Langsat &amp; Kota Masai",
            "<strong>Commercial &amp; Retail Rows:</strong> Taman Bukit Dahlia, Taman Air Biru &amp; Pasir Gudang town shoplots",
            "<strong>Industrial Shutter Engineering:</strong> Large-span motorized shutters, chain-hoist overrides, slat replacements &amp; motor troubleshooting"
        ],
        "faqs": [
            (
                "Which roller shutter material is best for coastal factories in Pasir Gudang?",
                "For coastal and high-humidity sites in Pasir Gudang, we recommend heavy-gauge powder-coated galvanized steel or corrosion-resistant aluminium slats paired with sealed industrial motors."
            ),
            (
                "Do you repair large warehouse roller shutters and 3-phase motors in Pasir Gudang?",
                "Yes. Our technicians service large-span factory shutters, limit switches, chain blocks, control boxes, and heavy-duty motors across Pasir Gudang."
            ),
            (
                "What is the starting price for roller shutters in Pasir Gudang?",
                f"Standard commercial and industrial roller shutter installation starts from {PRICE_FROM}, varying by opening span, slat gauge, and motor capacity."
            )
        ]
    },
    "senai": {
        "title": f"Roller Shutter Senai | Factory, Warehouse & Shopfront (From {PRICE_FROM})",
        "description": f"Industrial & commercial roller shutter installation from {PRICE_FROM}, motorized bay doors & fast repair across Senai Industrial Park & Airport City. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Senai",
        "lead": "Reliable heavy-duty roller shutters, automated warehouse bay doors, and responsive breakdown repairs across <strong>Senai</strong> industrial parks and commercial rows.",
        "body": (
            "As a major manufacturing and air-cargo logistics hub, Senai businesses cannot afford jammed loading bays or unresponsive shutter motors. "
            f"From Senai Industrial Park and i-Park to Senai town shoplots, we provide new installations from {PRICE_FROM}, slat replacements, and fast motor repairs."
        ),
        "coverage_title": "Senai Industrial &amp; Commercial Coverage",
        "coverage_items": [
            "<strong>Industrial &amp; Logistics Parks:</strong> Senai Industrial Park (Phase 1–4), i-Park @ Senai Airport City &amp; Desa Idaman",
            "<strong>Commercial Premises:</strong> Senai Utama, Taman Bintang &amp; main road shoplots",
            "<strong>Fast Breakdown Response:</strong> Jammed bay shutters, snapped springs, damaged bottom bars &amp; faulty remote receivers"
        ],
        "faqs": [
            (
                "Do you service factories and logistics warehouses in Senai Industrial Park?",
                "Yes. We regularly install, maintain, and repair heavy-duty motorized roller shutters for factories and warehouses throughout Senai."
            ),
            (
                "Can you replace dented slats caused by a forklift or lorry in Senai?",
                "Yes. If the shaft and motor are intact, we can replace only the damaged slats and realign the side guide tracks to save downtime and cost."
            )
        ]
    },
    "skudai": {
        "title": f"Roller Shutter Skudai | Shopfront, Motor & Repair (From {PRICE_FROM})",
        "description": f"Professional roller shutter installation (from {PRICE_FROM}), motor setup & urgent repair in Skudai, Taman Universiti, Sutera Utama & Mutiara Rini. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Skudai",
        "lead": "Smooth, quiet roller shutter installation, remote motor upgrades, and fast repairs for retail shops, eateries, and workshops in <strong>Skudai</strong>.",
        "body": (
            "Skudai is packed with busy commercial rows across Sutera Utama, Taman Universiti, Tun Aminah, and Mutiara Rini. "
            f"We help business owners keep operations running smoothly with new roller shutters starting from {PRICE_FROM}, spring tensioning, and reliable motor replacements."
        ),
        "coverage_title": "Skudai Commercial &amp; Light Industrial Coverage",
        "coverage_items": [
            "<strong>Major Commercial Hubs:</strong> Taman Sutera Utama, Taman Ungku Tun Aminah (TUTA), Taman Universiti &amp; Mutiara Rini",
            "<strong>Light Industrial &amp; Workshops:</strong> Sri Yaacob &amp; Skudai industrial rows",
            "<strong>On-Site Repair &amp; Upgrades:</strong> Noisy track alignment, broken springs, remote control pairing &amp; quiet motor retrofits"
        ],
        "faqs": [
            (
                "How fast can you repair a jammed shop shutter in Skudai?",
                "Send us a photo or short video on WhatsApp with your location in Skudai—we prioritize stuck-shutter cases for rapid on-site repair."
            ),
            (
                "What types of roller shutters do you install in Skudai?",
                f"We supply manual spring shutters, motorized galvanized shutters, perforated/see-through retail shutters, and aluminium shutters starting from {PRICE_FROM}."
            )
        ]
    },
    "iskandar-puteri": {
        "title": f"Roller Shutter Iskandar Puteri | Commercial & Industrial (From {PRICE_FROM})",
        "description": f"Modern commercial & industrial roller shutter installation from {PRICE_FROM}, motor servicing & repair in Iskandar Puteri, Bukit Indah, Eco Botanic & SiLC. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Iskandar Puteri",
        "lead": "Clean, modern roller shutter installations, automated motors, and prompt repair services for retail hubs and tech parks in <strong>Iskandar Puteri</strong>.",
        "body": (
            "From modern retail boulevards in Eco Botanic, Bukit Indah, and Horizon Hills to clean-tech factories in SiLC and Nusajaya Tech Park, "
            "properties in Iskandar Puteri demand neat finishes and dependable automation. We deliver tailored shutter solutions starting from "
            f"{PRICE_FROM} with responsive after-sales support."
        ),
        "coverage_title": "Iskandar Puteri Service Coverage",
        "coverage_items": [
            "<strong>Commercial &amp; Lifestyle Hubs:</strong> Bukit Indah, Eco Botanic, Horizon Hills, Medini &amp; Puteri Harbour",
            "<strong>Industrial &amp; Tech Parks:</strong> SiLC (Southern Industrial &amp; Logistic Clusters) &amp; Nusajaya Tech Park",
            "<strong>Aesthetic &amp; Functional Options:</strong> Powder-coated aluminium, perforated display shutters &amp; quiet remote motors"
        ],
        "faqs": [
            (
                "Do you supply powder-coated or perforated shutters for retail shops in Eco Botanic and Bukit Indah?",
                "Yes. We offer custom colour powder-coating and perforated/grilled shutter slats ideal for modern cafes, showrooms, and retail outlets."
            ),
            (
                "Do you cover factories in SiLC Iskandar Puteri?",
                "Yes. Our team handles both commercial shoplot shutters and heavy-duty industrial shutters across SiLC and Nusajaya."
            )
        ]
    },
    "tebrau": {
        "title": f"Roller Shutter Tebrau & Mount Austin | Installation & Repair (From {PRICE_FROM})",
        "description": f"Fast roller shutter installation (from {PRICE_FROM}), motor upgrade & repair across Tebrau, Mount Austin, Desa Tebrau & Johor Jaya. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Tebrau",
        "lead": "Prompt on-site roller shutter repair, quiet motor conversion, and new shutter installation from <strong>RM 26.00 / ft²</strong> across <strong>Tebrau</strong> and surrounding hubs.",
        "body": (
            "The Tebrau corridor—spanning Mount Austin, Taman Molek, Johor Jaya, and Desa Tebrau—is one of Johor Bahru's busiest commercial and light-industrial zones. "
            "We provide fast breakdown recovery for stuck shutters and supply durable manual or motorized shutters built for frequent daily use."
        ),
        "coverage_title": "Tebrau Corridor Coverage",
        "coverage_items": [
            "<strong>Vibrant Commercial Rows:</strong> Mount Austin, Taman Molek, Taman Johor Jaya, Desa Tebrau &amp; Taman Daya",
            "<strong>Tebrau Industrial Estates:</strong> Tebrau I, II, III &amp; IV factories and warehouses",
            "<strong>Complete Shutter Care:</strong> New fabrication, spring replacement, slat repair &amp; remote motor installation"
        ],
        "faqs": [
            (
                "Do you cover Mount Austin, Taman Molek, and Tebrau industrial areas?",
                "Yes. Our technicians operate daily throughout the entire Tebrau corridor for both commercial shoplots and industrial factories."
            ),
            (
                "How much does a new roller shutter cost in Tebrau?",
                f"Installation starts from {PRICE_FROM}, depending on shutter dimensions, material thickness, and manual or motorized operation."
            )
        ]
    },
    "batu-pahat": {
        "title": f"Roller Shutter Batu Pahat | Commercial & Factory Shutter (From {PRICE_FROM})",
        "description": f"Trusted roller shutter installation from {PRICE_FROM}, factory shutter servicing & urgent repair in Batu Pahat, Sri Gading & Tongkang Pechah. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Batu Pahat",
        "lead": "Durable roller shutter installation, heavy-duty industrial motors, and reliable on-site repairs for shoplots and factories in <strong>Batu Pahat</strong>.",
        "body": (
            "Known for its thriving textile, food processing, and manufacturing sectors alongside busy town shoplots, Batu Pahat relies on sturdy, long-lasting shutters. "
            f"We provide transparent pricing from {PRICE_FROM}, heavy-gauge slats, spring replacements, and motor upgrades across Batu Pahat."
        ),
        "coverage_title": "Batu Pahat Service Coverage",
        "coverage_items": [
            "<strong>Batu Pahat Town &amp; Commercial Areas:</strong> Jalan Rugayah, Taman Flora Utama, Bukit Pasir &amp; town centre shoplots",
            "<strong>Industrial Zones:</strong> Sri Gading Industrial Estate, Tongkang Pechah &amp; Peserai workshops",
            "<strong>On-Site Maintenance:</strong> Broken coil/torsion springs, jammed tracks, slat replacement &amp; motor repairs"
        ],
        "faqs": [
            (
                "Do you service factories in Sri Gading and Tongkang Pechah, Batu Pahat?",
                "Yes. We install and repair both commercial shoplot shutters and heavy-duty industrial shutters across Batu Pahat and nearby industrial estates."
            ),
            (
                "How can I get a quotation for my premises in Batu Pahat?",
                "Send a photo of your shutter and approximate width by height via WhatsApp for an upfront estimate and site measurement arrangement."
            )
        ]
    },
    "muar": {
        "title": f"Roller Shutter Muar | Furniture Factory & Shoplot Shutter (From {PRICE_FROM})",
        "description": f"Roller shutter installation from {PRICE_FROM}, heavy-duty warehouse shutters & fast repair in Muar, Bakri & Tanjung Agas. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Muar",
        "lead": "Heavy-duty roller shutters, automated motor systems, and dependable repairs for furniture factories, warehouses, and shoplots in <strong>Muar</strong>.",
        "body": (
            "From furniture manufacturing hubs in Bakri and Bukit Pasir to Tanjung Agas Industrial Area and Muar town shoplots, "
            f"we deliver custom-sized roller shutters starting from {PRICE_FROM} and prompt repairs for broken springs, dented slats, and faulty motors."
        ),
        "coverage_title": "Muar Commercial &amp; Industrial Coverage",
        "coverage_items": [
            "<strong>Industrial &amp; Factory Hubs:</strong> Tanjung Agas Industrial Area, Bakri &amp; Bukit Pasir manufacturing lots",
            "<strong>Muar Town Commercial Rows:</strong> Jalan Bakri, Jalan Abdullah, Sungai Abong &amp; retail shoplots",
            "<strong>Reliable Repairs &amp; Upgrades:</strong> Heavy-duty motor retrofits, spring tensioning &amp; damaged slat replacement"
        ],
        "faqs": [
            (
                "Do you supply large roller shutters for furniture factories and warehouses in Muar?",
                "Yes. We fabricate and install wide-span motorized roller shutters suitable for factory loading bays and storage warehouses in Muar."
            ),
            (
                "What is the starting rate for new roller shutters in Muar?",
                f"New roller shutter installation in Muar starts from {PRICE_FROM}, varying by dimensions, material specification, and motor setup."
            )
        ]
    },
    "kluang": {
        "title": f"Roller Shutter Kluang | Installation, Motor & Repair (From {PRICE_FROM})",
        "description": f"Professional roller shutter installation from {PRICE_FROM}, motor servicing & urgent repair for shoplots and factories in Kluang. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Kluang",
        "lead": "Reliable roller shutter supply, motorized upgrades, and responsive repair services for commercial shoplots and industrial units in <strong>Kluang</strong>.",
        "body": (
            "Serving Kluang town commercial rows, Mengkibol industrial lots, and surrounding businesses, "
            f"HTK Pintu Shutter Johor offers clear starting rates from {PRICE_FROM} and durable components engineered for smooth daily operation."
        ),
        "coverage_title": "Kluang Service Coverage",
        "coverage_items": [
            "<strong>Kluang Commercial Hubs:</strong> Kluang town centre, Taman Intan, Taman Kluang Barat &amp; retail rows",
            "<strong>Industrial &amp; Workshop Zones:</strong> Kawasan Perindustrian Mengkibol &amp; Jalan Batu Pahat workshops",
            "<strong>Complete Shutter Repairs:</strong> Jammed shutters, snapped springs, bent slats &amp; remote control issues"
        ],
        "faqs": [
            (
                "Do you provide both new installation and repair services in Kluang?",
                f"Yes. We handle new roller shutter installations from {PRICE_FROM} as well as spring, slat, track, and motor repairs across Kluang."
            )
        ]
    },
    "kulai": {
        "title": f"Roller Shutter Kulai | Commercial & Industrial Shutter (From {PRICE_FROM})",
        "description": f"Fast roller shutter installation from {PRICE_FROM}, industrial bay shutters & repair in Kulai, Indahpura & Saleng. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Kulai",
        "lead": "Prompt on-site roller shutter installation, motor conversion, and breakdown repairs across <strong>Kulai</strong> commercial and industrial hubs.",
        "body": (
            "With rapid industrial and commercial growth across Indahpura, Saleng, and Kulai town, reliable security shutters are essential. "
            f"We supply manual and motorized roller shutters starting from {PRICE_FROM} with fast repair turnaround."
        ),
        "coverage_title": "Kulai Service Coverage",
        "coverage_items": [
            "<strong>Commercial &amp; Retail Rows:</strong> Bandar Indahpura, Kulai town, Taman Putri &amp; Kelapa Sawit",
            "<strong>Industrial Parks:</strong> i-Park @ Indahpura, Saleng &amp; Sedenak industrial corridor",
            "<strong>Shutter Maintenance:</strong> Spring replacement, track alignment, slat repairs &amp; motor upgrades"
        ],
        "faqs": [
            (
                "Do you service factories in Indahpura and Saleng, Kulai?",
                "Yes. We regularly install and repair heavy-duty roller shutters for warehouses and factories across Indahpura, Saleng, and Kulai."
            )
        ]
    },
    "pengerang": {
        "title": f"Roller Shutter Pengerang | Industrial & Commercial Shutter (From {PRICE_FROM})",
        "description": f"Heavy-duty anti-rust roller shutter installation from {PRICE_FROM} & motor repair for industrial yards, warehouses & shoplots in Pengerang. Call {PHONE_DISPLAY}.",
        "h1": "Roller Shutter Installation &amp; Repair in Pengerang",
        "lead": "Corrosion-resistant heavy-duty roller shutters and reliable motor servicing for industrial contractors, warehouses, and shoplots in <strong>Pengerang</strong>.",
        "body": (
            "Coastal salt air and demanding industrial operations around Pengerang and Sungai Rengit require tough, anti-corrosion shutter specifications. "
            f"We provide heavy-duty galvanized and aluminium roller shutters starting from {PRICE_FROM} alongside dependable on-site servicing."
        ),
        "coverage_title": "Pengerang Service Coverage",
        "coverage_items": [
            "<strong>Industrial &amp; Contractor Yards:</strong> Pengerang Integrated Complex vicinity, workshops &amp; supply warehouses",
            "<strong>Commercial &amp; Town Rows:</strong> Sungai Rengit, Bandar Penawar &amp; Pengerang shoplots",
            "<strong>Anti-Corrosion Specifications:</strong> Powder-coated aluminium &amp; heavy-gauge GI slats built for coastal conditions"
        ],
        "faqs": [
            (
                "Can you supply anti-rust roller shutters for coastal sites in Pengerang?",
                "Yes. We offer marine-grade powder-coated aluminium and heavy-duty galvanized shutters specifically suited for coastal environments in Pengerang."
            )
        ]
    }
}

# ==========================================
# 6. 通用地区差异化文案与工具函数
# ==========================================
AREA_ANGLES = [
    (
        "commercial",
        "Whether you run a retail shoplot, F&amp;B outlet, or showroom in {area_name}, a jammed or faulty roller shutter disrupts daily business. We handle new installations, spring and slat repairs, and quiet motor upgrades across {area_name}, Johor."
    ),
    (
        "industrial",
        "Warehouses, workshops, and industrial lots around {area_name} rely on durable shutters and smooth motor operation. Our technicians inspect alignment, springs, tracks, and control units to keep heavy shutters moving reliably in {area_name}."
    ),
    (
        "mixed",
        "From shopfronts and garages to commercial and light-industrial units in {area_name}, we provide straightforward pricing starting from {price_from}, urgent breakdown repairs, and reliable automated shutter motor solutions across Johor."
    )
]

region_lookup = {slug: name for slug, name in regions_data}


def json_escape(text):
    return (
        text.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("&amp;", "&")
    )


def build_brand_badge_html():
    return (
        '<span class="d-inline-flex align-items-center gap-2 me-2">'
        '<span class="d-inline-flex align-items-center justify-content-center rounded-2 fw-bold text-white shadow-sm" '
        'style="width: 28px; height: 28px; background-color: #d97706; font-size: 0.95rem; line-height: 1;">H</span>'
        '<i class="fas fa-globe text-warning"></i>'
        '</span>'
    )


def get_area_body_copy(slug, area_name):
    if slug in SEO_PROFILES:
        return SEO_PROFILES[slug]["body"]
    idx = sum(ord(ch) for ch in slug) % len(AREA_ANGLES)
    _, template_str = AREA_ANGLES[idx]
    return template_str.format(area_name=area_name, price_from=PRICE_FROM)


def get_area_faqs(slug, area_name):
    if slug in SEO_PROFILES:
        return SEO_PROFILES[slug]["faqs"]
    return [
        (
            f"How much does roller shutter installation cost in {area_name}?",
            f"New roller shutter installation in {area_name}, Johor starts from {PRICE_FROM}, depending on opening width and height, slat material, and manual or motorized operation."
        ),
        (
            f"Do you handle urgent roller shutter repairs in {area_name}?",
            f"Yes. We repair jammed shutters, broken springs, dented slats, and faulty motors across {area_name} and surrounding Johor districts."
        ),
        (
            f"How can I get a fast quote in {area_name}?",
            f"Send a photo of your shutter or approximate width by height on WhatsApp ({PHONE_DISPLAY}) for an upfront estimate."
        )
    ]


def build_gallery_html(area_name):
    badge = build_brand_badge_html()
    return f"""
                    <div class="my-4">
                        <h3 class="h6 fw-bold text-dark mb-3 d-flex align-items-center">{badge}<span>Recent Roller Shutter Projects &amp; Workmanship</span></h3>
                        <div class="row g-3">
                            <div class="col-md-4">
                                <div class="border rounded-3 overflow-hidden h-100 bg-light">
                                    <img src="/images/photo1.jpg" alt="Commercial Shopfront Roller Shutter Installation in {area_name}, Johor" class="img-fluid w-100" style="height: 180px; object-fit: cover;" loading="lazy">
                                    <div class="p-2 small text-secondary text-center">Shopfront Roller Shutter Installation</div>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="border rounded-3 overflow-hidden h-100 bg-light">
                                    <img src="/images/photo2.jpg" alt="Heavy Duty Industrial Warehouse Roller Shutter in {area_name}" class="img-fluid w-100" style="height: 180px; object-fit: cover;" loading="lazy">
                                    <div class="p-2 small text-secondary text-center">Heavy-Duty Industrial &amp; Factory Shutter</div>
                                </div>
                            </div>
                            <div class="col-md-4">
                                <div class="border rounded-3 overflow-hidden h-100 bg-light">
                                    <img src="/images/photo3.jpg" alt="Roller Shutter Motor & Spring Repair Service in {area_name}" class="img-fluid w-100" style="height: 180px; object-fit: cover;" loading="lazy">
                                    <div class="p-2 small text-secondary text-center">Motorized Upgrade &amp; Spring Repair</div>
                                </div>
                            </div>
                        </div>
                    </div>"""


def build_faq_section_and_schema(faqs, area_name):
    faq_items_html = []
    faq_schema_entities = []
    for idx, (q, a) in enumerate(faqs):
        collapse_id = f"faqCollapse{idx}"
        expanded = "true" if idx == 0 else "false"
        btn_class = "accordion-button fw-semibold" if idx == 0 else "accordion-button collapsed fw-semibold"
        body_class = "accordion-collapse collapse show" if idx == 0 else "accordion-collapse collapse"
        faq_items_html.append(f"""
        <div class="accordion-item border rounded-3 mb-2 overflow-hidden">
            <h3 class="accordion-header">
                <button class="{btn_class}" type="button" data-bs-toggle="collapse" data-bs-target="#{collapse_id}" aria-expanded="{expanded}">
                    {q}
                </button>
            </h3>
            <div id="{collapse_id}" class="{body_class}" data-bs-parent="#localFaqAccordion">
                <div class="accordion-body text-secondary small">
                    {a}
                </div>
            </div>
        </div>""")

        faq_schema_entities.append(
            f'          {{\n'
            f'            "@type": "Question",\n'
            f'            "name": "{json_escape(q)}",\n'
            f'            "acceptedAnswer": {{\n'
            f'              "@type": "Answer",\n'
            f'              "text": "{json_escape(a)}"\n'
            f'            }}\n'
            f'          }}'
        )

    faq_html = f"""
        <section class="py-5 bg-white border-top">
            <div class="container">
                <div class="row justify-content-center">
                    <div class="col-lg-8">
                        <h2 class="h4 fw-bold text-center mb-4">Roller Shutter FAQs in {area_name}</h2>
                        <div class="accordion" id="localFaqAccordion">
                            {''.join(faq_items_html)}
                        </div>
                    </div>
                </div>
            </div>
        </section>"""

    faq_schema = (
        f',\n      {{\n'
        f'        "@context": "https://schema.org",\n'
        f'        "@type": "FAQPage",\n'
        f'        "mainEntity": [\n'
        + ",\n".join(faq_schema_entities) + "\n"
        f'        ]\n'
        f'      }}'
    )
    return faq_html, faq_schema


def build_local_coverage_html(slug):
    if slug not in SEO_PROFILES:
        return ""
    profile = SEO_PROFILES[slug]
    items = "\n".join(
        f'<li class="mb-2"><i class="fas fa-map-pin text-warning me-2"></i>{item}</li>'
        for item in profile["coverage_items"]
    )
    return f"""
                    <div class="p-4 bg-light rounded-4 border mb-4">
                        <h3 class="h6 fw-bold text-dark mb-3"><i class="fas fa-building text-warning me-2"></i>{profile["coverage_title"]}</h3>
                        <ul class="list-unstyled mb-0 small text-secondary">
                            {items}
                        </ul>
                    </div>"""


def build_landmarks_html(slug, area_name):
    if slug in landmarks_map:
        places_str = " &amp; ".join(landmarks_map[slug])
        text = f"Convenient on-site coverage near <strong>{places_str}</strong> and surrounding shoplots, factories &amp; commercial rows in {area_name}."
    else:
        near_names = [
            region_lookup[s]
            for s in nearby_map.get(slug, [])
            if s in region_lookup
        ][:2]
        if near_names:
            near_str = " &amp; ".join(near_names)
            text = f"Serving commercial shoplots, workshops, and industrial premises across {area_name}, with rapid technician dispatch between <strong>{near_str}</strong> and surrounding Johor districts."
        else:
            text = f"Serving commercial shoplots, warehouses, and residential garages across {area_name} and nearby Johor areas."
    return f'<p class="small text-muted mb-4"><i class="fas fa-location-dot text-warning me-2"></i>{text}</p>'


def build_nearby_links_html(slug, area_name):
    near_slugs = nearby_map.get(slug, [])
    links = []
    for s in near_slugs:
        if s in region_lookup:
            links.append(
                f'<a href="/{s}/" class="btn btn-sm btn-outline-secondary rounded-pill me-2 mb-2">'
                f'Roller Shutter {region_lookup[s]}</a>'
            )
    if not links:
        return ""
    return f"""
        <section class="py-4 bg-light border-top">
            <div class="container">
                <h2 class="h6 fw-bold text-dark mb-3">Nearby Johor Service Areas Around {area_name}</h2>
                <div>{''.join(links)}</div>
            </div>
        </section>"""


def render_area_page(slug, area_name):
    profile = SEO_PROFILES.get(slug, {})
    title = profile.get(
        "title",
        f"Roller Shutter {area_name}, Johor | Installation & Repair (From {PRICE_FROM})"
    )
    description = profile.get(
        "description",
        f"Professional roller shutter installation (from {PRICE_FROM}), motor upgrade & urgent repair in {area_name}, Johor. Call {PHONE_DISPLAY}."
    )
    h1 = profile.get("h1", f"Roller Shutter Installation &amp; Repair in {area_name}")
    lead = profile.get(
        "lead",
        f"Fast on-site roller shutter installation from <strong>{PRICE_FROM}</strong>, motorized upgrades, and urgent repairs for shoplots and industrial units in <strong>{area_name}, Johor</strong>."
    )
    body_copy = get_area_body_copy(slug, area_name)
    gallery_html = build_gallery_html(area_name)
    coverage_html = build_local_coverage_html(slug)
    landmarks_html = build_landmarks_html(slug, area_name)
    nearby_html = build_nearby_links_html(slug, area_name)
    faqs = get_area_faqs(slug, area_name)
    faq_html, faq_schema = build_faq_section_and_schema(faqs, area_name)
    brand_badge = build_brand_badge_html()

    wa_text = urllib.parse.quote(f"Hi {BRAND_NAME}, I need a roller shutter quote/repair in {area_name}, Johor.")
    wa_url = f"https://wa.me/{WA_NUMBER}?text={wa_text}"
    canonical_url = f"{DOMAIN}/{slug}/"

    return f"""<!DOCTYPE html>
<html lang="en-MY">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="icon" type="image/svg+xml" href="{FAVICON_DATA_URI}">
    <link rel="canonical" href="{canonical_url}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:image" content="{DOMAIN}/images/photo1.jpg">
    <meta property="og:url" content="{canonical_url}">
    <meta property="og:type" content="website">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" rel="stylesheet">
    <script type="application/ld+json">
    [
      {{
        "@context": "https://schema.org",
        "@type": "Service",
        "name": "Roller Shutter Installation & Repair in {json_escape(area_name)}",
        "image": "{DOMAIN}/images/photo1.jpg",
        "provider": {{
          "@type": "HomeAndConstructionBusiness",
          "name": "{BRAND_NAME}",
          "telephone": "+{WA_NUMBER}",
          "url": "{DOMAIN}"
        }},
        "areaServed": {{
          "@type": "City",
          "name": "{json_escape(area_name)}",
          "containedInPlace": {{
            "@type": "State",
            "name": "Johor"
          }}
        }},
        "offers": {{
          "@type": "Offer",
          "priceCurrency": "MYR",
          "price": "26.00",
          "description": "Roller shutter supply and installation starting from {PRICE_FROM}"
        }}
      }}{faq_schema}
    ]
    </script>
</head>
<body class="bg-white text-dark">
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark sticky-top">
        <div class="container">
            <a class="navbar-brand fw-bold text-warning d-inline-flex align-items-center" href="/">{brand_badge}<span>{BRAND_NAME}</span></a>
            <div class="d-flex gap-2">
                <a href="tel:{PHONE_TEL}" class="btn btn-outline-light btn-sm"><i class="fas fa-phone me-1"></i>{PHONE_DISPLAY}</a>
                <a href="{wa_url}" target="_blank" rel="noopener" class="btn btn-success btn-sm"><i class="fab fa-whatsapp me-1"></i>WhatsApp</a>
            </div>
        </div>
    </nav>

    <header class="py-5 bg-dark text-white">
        <div class="container">
            <nav aria-label="breadcrumb" class="mb-3">
                <ol class="breadcrumb small mb-0">
                    <li class="breadcrumb-item"><a href="/" class="text-warning text-decoration-none">Johor Home</a></li>
                    <li class="breadcrumb-item active text-white-50" aria-current="page">{area_name}</li>
                </ol>
            </nav>
            <h1 class="display-6 fw-bold mb-3">{h1}</h1>
            <p class="lead text-white-75 mb-4">{lead}</p>
            <div class="d-flex flex-wrap gap-3">
                <a href="{wa_url}" target="_blank" rel="noopener" class="btn btn-warning btn-lg fw-bold text-dark">
                    <i class="fab fa-whatsapp me-2"></i>Get Fast Quote in {area_name}
                </a>
                <a href="tel:{PHONE_TEL}" class="btn btn-outline-light btn-lg">
                    <i class="fas fa-phone me-2"></i>Call {PHONE_DISPLAY}
                </a>
            </div>
        </div>
    </header>

    <main class="py-5">
        <div class="container">
            <div class="row g-5">
                <div class="col-lg-8">
                    <h2 class="h4 fw-bold mb-3">Commercial &amp; Industrial Shutter Services in {area_name}</h2>
                    <p class="text-secondary mb-4">{body_copy}</p>
                    {landmarks_html}
                    {gallery_html}
                    {coverage_html}
                    <div class="row g-3 mt-2">
                        <div class="col-md-6">
                            <div class="p-3 border rounded-3 h-100">
                                <h3 class="h6 fw-bold"><i class="fas fa-plus-circle text-warning me-2"></i>New Shutter Installation</h3>
                                <p class="small text-secondary mb-0">Manual spring, motorized, perforated, and heavy-duty galvanized or aluminium shutters from <strong>{PRICE_FROM}</strong>.</p>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="p-3 border rounded-3 h-100">
                                <h3 class="h6 fw-bold"><i class="fas fa-wrench text-warning me-2"></i>Urgent Shutter &amp; Motor Repair</h3>
                                <p class="small text-secondary mb-0">On-site repair for stuck shutters, snapped springs, dented slats, misaligned tracks, and faulty remote motors.</p>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="col-lg-4">
                    <div class="p-4 bg-light border rounded-4">
                        <h3 class="h5 fw-bold mb-3">Quick WhatsApp Estimate</h3>
                        <p class="small text-secondary">Send us a photo of your shutter and approximate <strong>Width x Height</strong> for a fast quote in {area_name}.</p>
                        <ul class="small text-secondary ps-3 mb-4">
                            <li>Starting from <strong>{PRICE_FROM}</strong></li>
                            <li>Commercial shoplots &amp; factories</li>
                            <li>Same-day urgent repair dispatch</li>
                        </ul>
                        <a href="{wa_url}" target="_blank" rel="noopener" class="btn btn-success w-100 fw-bold">
                            <i class="fab fa-whatsapp me-2"></i>WhatsApp Photo Now
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </main>

    {faq_html}
    {nearby_html}

    <footer class="py-4 bg-dark text-white-50 small">
        <div class="container d-flex flex-column flex-md-row justify-content-between align-items-center gap-2">
            <div>&copy; 2026 {BRAND_NAME}. Serving Johor Bahru, Pasir Gudang, Senai, Skudai, Batu Pahat, Muar &amp; all Johor districts.</div>
            <div>
                <a href="https://rollershutter.htkdecor.com.my/" class="text-warning text-decoration-none">KL &amp; Selangor Branch</a>
            </div>
        </div>
    </footer>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>"""


def render_index_page():
    area_links = "\n".join(
        f'<div class="col-6 col-md-4 col-lg-3"><a href="/{slug}/" class="text-decoration-none text-dark d-block p-2 border rounded bg-white small fw-medium">'
        f'<i class="fas fa-angle-right text-warning me-1"></i>{name}</a></div>'
        for slug, name in regions_data
    )
    brand_badge = build_brand_badge_html()
    wa_text = urllib.parse.quote(f"Hi {BRAND_NAME}, I would like to enquire about roller shutter installation/repair in Johor.")
    wa_url = f"https://wa.me/{WA_NUMBER}?text={wa_text}"

    return f"""<!DOCTYPE html>
<html lang="en-MY">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Roller Shutter Johor | Installation, Motor & Urgent Repair (From {PRICE_FROM})</title>
    <meta name="description" content="Trusted roller shutter specialist across Johor Bahru, Pasir Gudang, Senai, Skudai, Batu Pahat, Muar & Kluang. New installation from {PRICE_FROM}. Call {PHONE_DISPLAY}.">
    <link rel="icon" type="image/svg+xml" href="{FAVICON_DATA_URI}">
    <link rel="canonical" href="{DOMAIN}/">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" rel="stylesheet">
</head>
<body class="bg-light text-dark">
    <nav class="navbar navbar-dark bg-dark sticky-top">
        <div class="container">
            <a class="navbar-brand fw-bold text-warning d-inline-flex align-items-center" href="/">{brand_badge}<span>{BRAND_NAME}</span></a>
            <div class="d-flex gap-2">
                <a href="tel:{PHONE_TEL}" class="btn btn-outline-light btn-sm">{PHONE_DISPLAY}</a>
                <a href="{wa_url}" target="_blank" rel="noopener" class="btn btn-success btn-sm">WhatsApp</a>
            </div>
        </div>
    </nav>

    <header class="py-5 bg-dark text-white text-center">
        <div class="container">
            <h1 class="display-5 fw-bold mb-3">Roller Shutter Installation &amp; Repair Across Johor</h1>
            <p class="lead text-white-75 mb-4">Commercial shoplots, factories, warehouses &amp; residential shutters starting from <strong>{PRICE_FROM}</strong>.</p>
            <a href="{wa_url}" target="_blank" rel="noopener" class="btn btn-warning btn-lg fw-bold text-dark">
                <i class="fab fa-whatsapp me-2"></i>Get Free Johor Quotation
            </a>
        </div>
    </header>

    <main class="py-5">
        <div class="container">
            <div class="row g-3 mb-5">
                <div class="col-md-4">
                    <div class="border rounded-3 overflow-hidden bg-white shadow-sm">
                        <img src="/images/photo1.jpg" alt="Commercial Shopfront Roller Shutter Johor" class="img-fluid w-100" style="height: 220px; object-fit: cover;">
                        <div class="p-3 fw-semibold small text-center">Commercial Shoplot Roller Shutters</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="border rounded-3 overflow-hidden bg-white shadow-sm">
                        <img src="/images/photo2.jpg" alt="Heavy Duty Industrial Roller Shutter Johor" class="img-fluid w-100" style="height: 220px; object-fit: cover;">
                        <div class="p-3 fw-semibold small text-center">Heavy-Duty Industrial &amp; Warehouse Shutters</div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="border rounded-3 overflow-hidden bg-white shadow-sm">
                        <img src="/images/photo3.jpg" alt="Roller Shutter Motor & Spring Repair Johor" class="img-fluid w-100" style="height: 220px; object-fit: cover;">
                        <div class="p-3 fw-semibold small text-center">Motorized Upgrades &amp; Urgent Repairs</div>
                    </div>
                </div>
            </div>

            <h2 class="h4 fw-bold mb-4 d-flex align-items-center">{brand_badge}<span>All 60 Johor Coverage Areas</span></h2>
            <div class="row g-2">
                {area_links}
            </div>
        </div>
    </main>

    <footer class="py-4 bg-dark text-white-50 small">
        <div class="container d-flex justify-content-between">
            <span>&copy; 2026 {BRAND_NAME}</span>
            <a href="https://rollershutter.htkdecor.com.my/" class="text-warning text-decoration-none">KL &amp; Selangor Branch</a>
        </div>
    </footer>
</body>
</html>"""


def generate_sitemap():
    urls = [
        f"""  <url>
    <loc>{DOMAIN}/</loc>
    <lastmod>{TODAY_STR}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>"""
    ]
    for slug, _ in regions_data:
        priority = "0.9" if slug in SEO_PROFILES else "0.8"
        urls.append(
            f"""  <url>
    <loc>{DOMAIN}/{slug}/</loc>
    <lastmod>{TODAY_STR}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>{priority}</priority>
  </url>"""
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(os.path.join(OUTPUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(render_index_page())

    for slug, area_name in regions_data:
        area_dir = os.path.join(OUTPUT_DIR, slug)
        os.makedirs(area_dir, exist_ok=True)
        with open(os.path.join(area_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_area_page(slug, area_name))

    with open(os.path.join(OUTPUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(generate_sitemap())

    with open(os.path.join(OUTPUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")

    print(f"成功生成 Johor Subdomain 静态站点：共 {len(regions_data)} 个地区页面 + 首页 + sitemap.xml -> 输出目录: ./{OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
