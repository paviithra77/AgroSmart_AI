import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

FIGURES_DIR = r"C:\Users\Pavithra\.gemini\antigravity\scratch\agrosmart_ai\docs\figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

def generate_workflow():
    fig, ax = plt.subplots(figsize=(14, 9.5), dpi=300)
    ax.set_xlim(0, 140)
    ax.set_ylim(0, 95)
    ax.axis('off')

    # Background canvas
    ax.add_patch(patches.Rectangle((0, 0), 140, 95, fc="#FAFCFB", ec="none"))

    # Title Banner
    ax.add_patch(patches.FancyBboxPatch((5, 85), 130, 8, boxstyle="round,pad=0.5", ec="#1B5E3C", fc="#1B5E3C", lw=1.5))
    ax.text(70, 89, "AgroSmart End-to-End Operational Workflow", ha='center', va='center', fontsize=14, fontweight='bold', color="#FFFFFF")
    ax.text(70, 86.2, "On-Device Edge AI Foliar Diagnosis • Market Transparency • Vernacular Advisory", ha='center', va='center', fontsize=9, color="#E8F5E9")

    # Helper function for stage boxes
    def draw_stage_column(x, y, w, h, stage_num, title, color_theme, bg_color):
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.8", ec=color_theme, fc=bg_color, lw=1.5))
        # Header banner
        ax.add_patch(patches.FancyBboxPatch((x, y + h - 6), w, 6, boxstyle="round,pad=0.3", ec=color_theme, fc=color_theme, lw=1))
        ax.text(x + w/2, y + h - 3, f"STAGE {stage_num}: {title.upper()}", ha='center', va='center', fontsize=8.5, fontweight='bold', color="#FFFFFF")

    # Step 1: Input & Data Acquisition (x: 6 to 34)
    draw_stage_column(6, 6, 28, 76, "1", "Field Data Acquisition", "#1B5E3C", "#F1F8F4")
    
    steps_s1 = [
        ("Mobile Camera / Gallery", "Capture diseased foliar leaf\nor harvested produce sample", 10),
        ("GPS Geolocation", "Fetch device coordinates\n(or select State/District)", 28),
        ("Vernacular Selection", "Choose preferred language\n(10 Indian dialects supported)", 46),
        ("Crop Domain Context", "Select category: Fruits,\nVegetables, Greens, Field Crops", 64)
    ]
    for title, desc, y_offset in steps_s1:
        y = 78 - y_offset
        ax.add_patch(patches.FancyBboxPatch((8, y), 24, 11, boxstyle="round,pad=0.4", ec="#2E7D32", fc="#FFFFFF", lw=1))
        ax.text(20, y + 7.5, title, ha='center', va='center', fontsize=7.8, fontweight='bold', color="#1B5E3C")
        ax.text(20, y + 3.2, desc, ha='center', va='center', fontsize=6.2, color="#444444")
        if y_offset < 64:
            ax.annotate("", xy=(20, y-1.5), xytext=(20, y), arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.2))

    # Step 2: Edge Preprocessing & TFLite Inference (x: 39 to 67)
    draw_stage_column(39, 6, 28, 76, "2", "Edge AI Inference", "#0D47A1", "#F0F5FA")

    steps_s2 = [
        ("Tensor Transformation", "Decode bitmap & crop ROI\nResize to 224x224x3 tensor", 10),
        ("Tensor Normalization", "Rescale [0, 255] pixels to\n[-1.0, 1.0] float32 array", 28),
        ("TFLite Engine Runtime", "Execute C++ Interpreter on\nMobileNetV2 Depthwise CNN", 46),
        ("Softmax Classification", "Compute class probability\ndistribution vector across K classes", 64)
    ]
    for title, desc, y_offset in steps_s2:
        y = 78 - y_offset
        ax.add_patch(patches.FancyBboxPatch((41, y), 24, 11, boxstyle="round,pad=0.4", ec="#1565C0", fc="#FFFFFF", lw=1))
        ax.text(53, y + 7.5, title, ha='center', va='center', fontsize=7.8, fontweight='bold', color="#0D47A1")
        ax.text(53, y + 3.2, desc, ha='center', va='center', fontsize=6.2, color="#444444")
        if y_offset < 64:
            ax.annotate("", xy=(53, y-1.5), xytext=(53, y), arrowprops=dict(arrowstyle="->", color="#1565C0", lw=1.2))

    # Step 3: Decision & Guard Verification (x: 72 to 100)
    draw_stage_column(72, 6, 28, 76, "3", "Agronomic Advisory Engine", "#E65100", "#FFF8F2")

    # Decision diamond
    diamond = patches.Polygon([[86, 73], [98, 68], [86, 63], [74, 68]], ec="#E65100", fc="#FFE0B2", lw=1.2)
    ax.add_patch(diamond)
    ax.text(86, 69, "Confidence >= 60%?", ha='center', va='center', fontsize=7.2, fontweight='bold', color="#BF360C")
    ax.text(86, 65.5, "& Verified Species", ha='center', va='center', fontsize=6, color="#BF360C")

    # Pass branch -> Advisory
    ax.add_patch(patches.FancyBboxPatch((74, 46), 24, 12, boxstyle="round,pad=0.4", ec="#2E7D32", fc="#FFFFFF", lw=1))
    ax.text(86, 54, "ICAR Treatment Protocols", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#1B5E3C")
    ax.text(86, 49.5, "Cultural, biological antagonist &\napproved chemical dosages", ha='center', va='center', fontsize=6.2, color="#444444")

    # Open-Meteo & AGMARKNET
    ax.add_patch(patches.FancyBboxPatch((74, 28), 24, 12, boxstyle="round,pad=0.4", ec="#0288D1", fc="#FFFFFF", lw=1))
    ax.text(86, 36, "Microclimate Spray Advisory", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#01579B")
    ax.text(86, 31.5, "Open-Meteo hourly forecast:\nwind velocity & fungal risk", ha='center', va='center', fontsize=6.2, color="#444444")

    ax.add_patch(patches.FancyBboxPatch((74, 10), 24, 12, boxstyle="round,pad=0.4", ec="#F57F17", fc="#FFFFFF", lw=1))
    ax.text(86, 18, "APMC Mandi Rates Tracking", ha='center', va='center', fontsize=7.8, fontweight='bold', color="#E65100")
    ax.text(86, 13.5, "AGMARKNET modal prices (₹/Qtl)\nwith local SQLite cache fallback", ha='center', va='center', fontsize=6.2, color="#444444")

    # Connectors in Stage 3
    ax.annotate("", xy=(86, 58), xytext=(86, 63), arrowprops=dict(arrowstyle="->", color="#1B5E3C", lw=1.2))
    ax.text(88, 60.5, "Yes", fontsize=7, fontweight='bold', color="#1B5E3C")

    ax.annotate("", xy=(86, 40), xytext=(86, 46), arrowprops=dict(arrowstyle="->", color="#0288D1", lw=1.2))
    ax.annotate("", xy=(86, 22), xytext=(86, 28), arrowprops=dict(arrowstyle="->", color="#F57F17", lw=1.2))

    # Fail branch -> Guard Alert
    ax.add_patch(patches.FancyBboxPatch((104, 63), 31, 10, boxstyle="round,pad=0.4", ec="#C62828", fc="#FFEBEE", lw=1))
    ax.text(119.5, 69, "Guard: Inconclusive / Trial Crop", ha='center', va='center', fontsize=7.5, fontweight='bold', color="#C62828")
    ax.text(119.5, 65.5, "Show 'Validation in Progress' alert\nPrompt for clearer image capture", ha='center', va='center', fontsize=6.2, color="#B71C1C")
    
    ax.annotate("", xy=(104, 68), xytext=(98, 68), arrowprops=dict(arrowstyle="->", color="#C62828", lw=1.2))
    ax.text(100.5, 69.8, "No", fontsize=7, fontweight='bold', color="#C62828")

    # Step 4: Vernacular Voice & Diagnostic Card Export (x: 105 to 135)
    draw_stage_column(105, 6, 29, 52, "4", "Vernacular TTS & Export", "#6A1B9A", "#F8F2FA")

    steps_s4 = [
        ("Multilingual Speech Synthesis", "Flutter TTS maps 10 Indian dialects\n(Kannada, Hindi, Telugu, etc.)\nSpoken advice for illiterate farmers", 10),
        ("Diagnostic PDF Health Card", "Compile scan photo, coordinates,\nseverity & ICAR treatment\nOne-click print / WhatsApp share", 25),
        ("Encrypted SQLite Persistence", "Archive scan history locally\nin agrosmart.db for offline review", 40)
    ]
    for title, desc, y_offset in steps_s4:
        y = 54 - y_offset
        ax.add_patch(patches.FancyBboxPatch((107, y), 25, 11, boxstyle="round,pad=0.4", ec="#8E24AA", fc="#FFFFFF", lw=1))
        ax.text(119.5, y + 7.5, title, ha='center', va='center', fontsize=7.5, fontweight='bold', color="#4A148C")
        ax.text(119.5, y + 3.2, desc, ha='center', va='center', fontsize=6.2, color="#444444")
        if y_offset < 40:
            ax.annotate("", xy=(119.5, y-1.5), xytext=(119.5, y), arrowprops=dict(arrowstyle="->", color="#8E24AA", lw=1.2))

    # Cross-Stage Connecting Arrows
    # Stage 1 to Stage 2
    ax.annotate("", xy=(39, 44), xytext=(34, 44), arrowprops=dict(arrowstyle="->", color="#1B5E3C", lw=2))
    ax.text(36.5, 46, "Raw\nImage", ha='center', fontsize=6.8, fontweight='bold', color="#1B5E3C")

    # Stage 2 to Stage 3
    ax.annotate("", xy=(72, 44), xytext=(67, 44), arrowprops=dict(arrowstyle="->", color="#0D47A1", lw=2))
    ax.text(69.5, 46, "TFLite\nClass", ha='center', fontsize=6.8, fontweight='bold', color="#0D47A1")

    # Stage 3 to Stage 4
    ax.annotate("", xy=(105, 30), xytext=(98, 30), arrowprops=dict(arrowstyle="->", color="#6A1B9A", lw=2))
    ax.text(101.5, 32, "Advisory\nPayload", ha='center', fontsize=6.8, fontweight='bold', color="#6A1B9A")

    # Save outputs
    out_png = os.path.join(FIGURES_DIR, "workflow_diagram.png")
    out_svg = os.path.join(FIGURES_DIR, "workflow_diagram.svg")
    fig.savefig(out_png, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(out_svg, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print(f"Workflow diagrams saved:\n- {out_png}\n- {out_svg}")

if __name__ == "__main__":
    generate_workflow()
