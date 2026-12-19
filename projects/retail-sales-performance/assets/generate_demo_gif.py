"""Build a lightweight animated walkthrough from reproducible analysis charts."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
RETAIL = ROOT / "projects" / "retail-sales-performance"
COHORT = ROOT / "projects" / "customer-cohort-retention"
OUTPUT = RETAIL / "assets" / "retail-project-demo.gif"
slides = [
    ("01 · MONTHLY SALES PERFORMANCE", RETAIL / "outputs" / "monthly_revenue.png"),
    ("02 · COUNTRY CONTRIBUTION", RETAIL / "outputs" / "top_countries.png"),
    ("03 · TOP PRODUCTS", RETAIL / "outputs" / "top_products.png"),
    ("04 · CUSTOMER COHORT RETENTION", COHORT / "outputs" / "cohort_retention_heatmap.png"),
]
W, H = 1200, 720
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 23)
bold = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
frames = []
for title, path in slides:
    if not path.exists():
        raise FileNotFoundError(f"Expected chart missing: {path}")
    chart = Image.open(path).convert("RGB")
    chart.thumbnail((1100, 590), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (W, H), "#f5f7fb")
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle((24, 20, W - 24, H - 20), radius=22, fill="white")
    draw.text((58, 48), "DATA ANALYTICS LAB  /  ONLINE RETAIL", font=font, fill="#64748b")
    draw.text((58, 92), title, font=bold, fill="#172b4d")
    canvas.paste(chart, ((W-chart.width)//2, 150+(530-chart.height)//2))
    draw.text((58, H-62), "Python  ·  SQL  ·  Customer Analytics  ·  Reproducible workflow", font=font, fill="#64748b")
    frames.append(canvas)
frames[0].save(OUTPUT, save_all=True, append_images=frames[1:],
               duration=[1500, 1500, 1500, 1900], loop=0, optimize=True)
print(f"Created {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)")
