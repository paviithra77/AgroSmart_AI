import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

FIGURES_DIR = r"C:\Users\Pavithra\.gemini\antigravity\scratch\agrosmart_ai\docs\figures"

def create_phone_frame(ax, title):
    # Phone outer body
    ax.add_patch(patches.FancyBboxPatch((15, 2), 70, 96, boxstyle="round,pad=1.5", ec="#222222", fc="#0A1810", lw=3))
    # Phone screen
    ax.add_patch(patches.FancyBboxPatch((17, 5), 66, 90, boxstyle="round,pad=0.8", ec="#333333", fc="#0B2014", lw=1))
    # App Bar
    ax.add_patch(patches.Rectangle((17, 86), 66, 9, ec="none", fc="#123B24"))
    ax.text(22, 90.5, title, fontsize=9.5, fontweight='bold', color="#FFFFFF", va='center')
    # Signal / Battery indicators
    ax.text(78, 90.5, "●●● 4G 98%", fontsize=6.5, color="#A5D6A7", va='center')

def make_ui_snapshots():
    # 1. Fig 7.1: Dashboard
    fig, ax = plt.subplots(figsize=(5.5, 7.5), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
    create_phone_frame(ax, "AgroSmart AI Hub")
    
    # Weather Banner
    ax.add_patch(patches.FancyBboxPatch((20, 68), 60, 15, boxstyle="round,pad=0.5", ec="#2E7D32", fc="#1B4D31"))
    ax.text(23, 79, "Kolar, Karnataka • 28°C", fontsize=8.5, fontweight='bold', color="#FFFFFF")
    ax.text(23, 74, "Humidity: 64% | Wind: 11 km/h", fontsize=7.2, color="#A5D6A7")
    ax.text(23, 70, "Favourable Spray Conditions", fontsize=7, color="#FDE047", fontweight='bold')

    # Action Cards Grid
    cards = [
        ("Foliar Disease\nDiagnosis", 20, 48, 28, 16, "#1E5838"),
        ("Produce Freshness\nGrading", 52, 48, 28, 16, "#1E5838"),
        ("Live Mandi Rates\n(AGMARKNET)", 20, 28, 28, 16, "#1E5838"),
        ("Crop Advisory\n& Soil Guides", 52, 28, 28, 16, "#1E5838")
    ]
    for text, x, y, w, h, col in cards:
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5", ec="#388E3C", fc=col))
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=7.2, fontweight='bold', color="#FFFFFF")

    # Bottom Audio Guidance Button
    ax.add_patch(patches.FancyBboxPatch((20, 10), 60, 12, boxstyle="round,pad=0.5", ec="#F57F17", fc="#FBC02D"))
    ax.text(50, 16, "Listen Daily Audio Advisory (Kannada / Hindi / English)", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#1B5E3C")

    fig.savefig(os.path.join(FIGURES_DIR, "fig7_1_dashboard.png"), bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)

    # 2. Fig 7.2: Foliar Disease Screen
    fig, ax = plt.subplots(figsize=(5.5, 7.5), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
    create_phone_frame(ax, "Diagnosis: Tomato Late Blight")
    
    # Image frame placeholder
    ax.add_patch(patches.Rectangle((22, 58), 56, 25, ec="#4CAF50", fc="#1F3D2B"))
    ax.text(50, 70.5, "[ Foliar Leaf Image Analyzed ]\nTomato Leaf Specimen", ha='center', va='center', fontsize=7.5, color="#A5D6A7")
    
    # Result badge
    ax.add_patch(patches.FancyBboxPatch((22, 46), 56, 9, boxstyle="round,pad=0.4", ec="#E53935", fc="#B71C1C"))
    ax.text(50, 50.5, "Pathogen: Phytophthora infestans (95.4%)", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#FFFFFF")

    # Treatment card
    ax.add_patch(patches.FancyBboxPatch((22, 22), 56, 21, boxstyle="round,pad=0.5", ec="#2E7D32", fc="#143622"))
    ax.text(25, 38.5, "ICAR Recommended Control:", fontsize=7.5, fontweight='bold', color="#FDE047")
    ax.text(25, 33.5, "• Cultural: Destroy infected foliage immediately.", fontsize=6.8, color="#FFFFFF")
    ax.text(25, 29, "• Bio: Spray Trichoderma harzianum @ 5g/L.", fontsize=6.8, color="#FFFFFF")
    ax.text(25, 24.5, "• Chem: Mancozeb 75% WP @ 2.5g/L water.", fontsize=6.8, color="#FFFFFF")

    # Actions: TTS & PDF
    ax.add_patch(patches.FancyBboxPatch((22, 9), 26, 9, boxstyle="round,pad=0.4", ec="#FBC02D", fc="#F57F17"))
    ax.text(35, 13.5, "Listen Audio (TTS)", ha='center', va='center', fontsize=7, fontweight='bold', color="#FFFFFF")

    ax.add_patch(patches.FancyBboxPatch((52, 9), 26, 9, boxstyle="round,pad=0.4", ec="#0288D1", fc="#0277BD"))
    ax.text(65, 13.5, "Export PDF Card", ha='center', va='center', fontsize=7, fontweight='bold', color="#FFFFFF")

    fig.savefig(os.path.join(FIGURES_DIR, "fig7_2_disease_screen.png"), bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)

    # 3. Fig 7.3: Freshness Screen
    fig, ax = plt.subplots(figsize=(5.5, 7.5), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
    create_phone_frame(ax, "Produce Freshness Assessment")

    ax.add_patch(patches.Rectangle((22, 58), 56, 25, ec="#4CAF50", fc="#1F3D2B"))
    ax.text(50, 70.5, "[ Harvested Produce Image ]\nCapsicum / Bell Pepper", ha='center', va='center', fontsize=7.5, color="#A5D6A7")

    ax.add_patch(patches.FancyBboxPatch((22, 45), 56, 10, boxstyle="round,pad=0.4", ec="#43A047", fc="#1B5E20"))
    ax.text(50, 50, "GRADE: FRESH PRODUCE (96.8% Confidence)", ha='center', va='center', fontsize=7.2, fontweight='bold', color="#FFFFFF")

    ax.add_patch(patches.FancyBboxPatch((22, 22), 56, 20, boxstyle="round,pad=0.5", ec="#2E7D32", fc="#143622"))
    ax.text(25, 37.5, "Post-Harvest Storage Recommendations:", fontsize=7.5, fontweight='bold', color="#FDE047")
    ax.text(25, 32.5, "• Estimated Market Shelf Life: 6 - 8 Days.", fontsize=6.8, color="#FFFFFF")
    ax.text(25, 28, "• Optimal Temperature: 7°C to 10°C (85% RH).", fontsize=6.8, color="#FFFFFF")
    ax.text(25, 23.5, "• Suitable for APMC Grade A market dispatch.", fontsize=6.8, color="#FFFFFF")

    fig.savefig(os.path.join(FIGURES_DIR, "fig7_3_freshness_screen.png"), bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)

    # 4. Fig 7.4: Mandi Screen
    fig, ax = plt.subplots(figsize=(5.5, 7.5), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis('off')
    create_phone_frame(ax, "Live AGMARKNET Mandi Rates")

    # Filter Box
    ax.add_patch(patches.FancyBboxPatch((22, 72), 56, 12, boxstyle="round,pad=0.4", ec="#2E7D32", fc="#173E28"))
    ax.text(25, 80, "State: Karnataka | District: Kolar", fontsize=7.2, fontweight='bold', color="#FFFFFF")
    ax.text(25, 75, "Commodity: Tomato | APMC Market: Kolar", fontsize=6.8, color="#A5D6A7")

    # Rate Cards
    rates = [
        ("Modal Price", "₹ 1,850 / Qtl", "#2E7D32", 60),
        ("Minimum Rate", "₹ 1,400 / Qtl", "#1565C0", 47),
        ("Maximum Rate", "₹ 2,200 / Qtl", "#C62828", 34)
    ]
    for label, val, col, y in rates:
        ax.add_patch(patches.FancyBboxPatch((22, y), 56, 10, boxstyle="round,pad=0.4", ec=col, fc="#143622"))
        ax.text(25, y+5, label, fontsize=7.2, color="#E0E0E0")
        ax.text(74, y+5, val, fontsize=8, fontweight='bold', color="#FFFFFF", ha='right')

    ax.add_patch(patches.FancyBboxPatch((22, 14), 56, 16, boxstyle="round,pad=0.4", ec="#388E3C", fc="#0D2E1A"))
    ax.text(50, 24, "Daily Arrivals: 142 Metric Tonnes", ha='center', fontsize=7, color="#A5D6A7")
    ax.text(50, 18, "Price Trend: +4.2% Compared to Last Week", ha='center', fontsize=7.2, fontweight='bold', color="#FDE047")

    fig.savefig(os.path.join(FIGURES_DIR, "fig7_4_mandi_screen.png"), bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("UI snapshots created successfully!")

if __name__ == "__main__":
    make_ui_snapshots()
