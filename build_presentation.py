import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def main():
    prs = Presentation()
    
    # Set 16:9 widescreen dimensions
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Color Palette Definitions (Emergency Response & Traffic Intelligence)
    DARK_RED = RGBColor(185, 28, 28)     # #B91C1C (Primary)
    CHARCOAL = RGBColor(17, 24, 39)      # #111827 (Secondary)
    AMBER = RGBColor(245, 158, 11)       # #F59E0B (Accent)
    WHITE = RGBColor(255, 255, 255)      # #FFFFFF (Background)
    LIGHT_GRAY = RGBColor(243, 244, 246)  # #F3F4F6 (Supporting)
    TEXT_DARK = RGBColor(31, 41, 55)     # #1F2937 (Body Dark)
    TEXT_LIGHT = RGBColor(249, 250, 251)  # #F9F9F9 (Body Light)
    BORDER_GRAY = RGBColor(209, 213, 219) # #D1D5DB (Borders)
    
    # Layout constant: Blank layout is usually layout index 6 in default templates
    blank_layout = prs.slide_layouts[6]
    
    # Image directory
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    IMG_DIR = os.path.join(BASE_DIR, "images")
    
    # Helper: Set slide background color
    def set_bg(slide, color):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = color
        
    # Helper: Add the standard top header bar for content slides
    def add_header(slide, title_text):
        # Header bar
        header_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.8))
        header_bar.fill.solid()
        header_bar.fill.fore_color.rgb = CHARCOAL
        header_bar.line.color.rgb = CHARCOAL
        
        # Red line indicator below header
        accent_strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.8), Inches(13.333), Inches(0.08))
        accent_strip.fill.solid()
        accent_strip.fill.fore_color.rgb = DARK_RED
        accent_strip.line.color.rgb = DARK_RED
        
        # Header text
        tx_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.1), Inches(12.333), Inches(0.6))
        tf = tx_box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0)
        tf.margin_top = Inches(0)
        
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Arial'
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    # Helper: Draw rounded card with text
    def draw_card(slide, left, top, width, height, bg_color, border_color, title, bullets, title_color=CHARCOAL, text_color=TEXT_DARK, font_size=12, is_title_card=False):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1.5)
        else:
            card.line.color.rgb = bg_color
            
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)
        
        # Title
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = 'Arial'
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = title_color
        p.space_after = Pt(8)
        
        # Bullets
        for bp in bullets:
            p_bp = tf.add_paragraph()
            p_bp.text = "• " + bp
            p_bp.font.name = 'Arial'
            p_bp.font.size = Pt(font_size)
            p_bp.font.color.rgb = text_color
            p_bp.space_after = Pt(4)
            p_bp.space_before = Pt(0)
            
        return card

    # Helper: Add image with a thin border card behind it
    def add_image_with_border(slide, left, top, width, height, filename):
        filepath = os.path.join(IMG_DIR, filename)
        if os.path.exists(filepath):
            # Backing card
            back_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left - Inches(0.04), top - Inches(0.04), width + Inches(0.08), height + Inches(0.08))
            back_card.fill.solid()
            back_card.fill.fore_color.rgb = WHITE
            back_card.line.color.rgb = BORDER_GRAY
            back_card.line.width = Pt(1.5)
            
            # Place image
            slide.shapes.add_picture(filepath, left, top, width, height)
        else:
            print(f"Warning: Image {filename} not found at {filepath}")
            # Placeholder card
            draw_card(slide, left, top, width, height, LIGHT_GRAY, DARK_RED, f"Image Missing: {filename}", ["Please insert image manually."])

    # ==================== SLIDE 1: TITLE SLIDE ====================
    slide1 = prs.slides.add_slide(blank_layout)
    set_bg(slide1, CHARCOAL)
    
    # Left accent bar (Traffic Intelligence Overlay indicator)
    left_accent = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.4), Inches(7.5))
    left_accent.fill.solid()
    left_accent.fill.fore_color.rgb = DARK_RED
    left_accent.line.color.rgb = DARK_RED
    
    top_accent = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(0), Inches(12.933), Inches(0.1))
    top_accent.fill.solid()
    top_accent.fill.fore_color.rgb = AMBER
    top_accent.line.color.rgb = AMBER
    
    # Title & Subtitle box
    t_box = slide1.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.333), Inches(2.2))
    tf1 = t_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "ROAD ACCIDENT PREDICTION SYSTEM"
    p1.font.name = 'Arial'
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = WHITE
    p1.space_after = Pt(10)
    
    p2 = tf1.add_paragraph()
    p2.text = "An Enterprise ML-Powered Road Safety Analytics & Hazard Prediction Platform"
    p2.font.name = 'Arial'
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = AMBER
    
    # Info panel Left: Submitted by
    info_left = slide1.shapes.add_textbox(Inches(1.0), Inches(3.6), Inches(5.0), Inches(2.0))
    tfl = info_left.text_frame
    tfl.word_wrap = True
    p_l1 = tfl.paragraphs[0]
    p_l1.text = "Submitted By:"
    p_l1.font.name = 'Arial'
    p_l1.font.size = Pt(13)
    p_l1.font.bold = True
    p_l1.font.color.rgb = AMBER
    p_l1.space_after = Pt(4)
    
    p_l2 = tfl.add_paragraph()
    p_l2.text = "JASEEMA J R\nRegister No: 65424823003\nMSc Computer Science"
    p_l2.font.name = 'Arial'
    p_l2.font.size = Pt(14)
    p_l2.font.bold = True
    p_l2.font.color.rgb = WHITE
    p_l2.space_after = Pt(8)
    
    p_l3 = tfl.add_paragraph()
    p_l3.text = "College of Applied Science, Dhanuvachapuram"
    p_l3.font.name = 'Arial'
    p_l3.font.size = Pt(12)
    p_l3.font.color.rgb = LIGHT_GRAY
    
    # Info panel Right: Guided by
    info_right = slide1.shapes.add_textbox(Inches(7.0), Inches(3.6), Inches(5.0), Inches(2.0))
    tfr = info_right.text_frame
    tfr.word_wrap = True
    p_r1 = tfr.paragraphs[0]
    p_r1.text = "Under the Guidance of:"
    p_r1.font.name = 'Arial'
    p_r1.font.size = Pt(13)
    p_r1.font.bold = True
    p_r1.font.color.rgb = AMBER
    p_r1.space_after = Pt(4)
    
    p_r2 = tfr.add_paragraph()
    p_r2.text = "Mr. SHAJI ANTONY\nHead of Department\nDepartment of Computer Science"
    p_r2.font.name = 'Arial'
    p_r2.font.size = Pt(14)
    p_r2.font.bold = True
    p_r2.font.color.rgb = WHITE
    
    # Footer Academic Year
    footer_box = slide1.shapes.add_textbox(Inches(1.0), Inches(6.0), Inches(11.333), Inches(0.8))
    tff = footer_box.text_frame
    p_f = tff.paragraphs[0]
    p_f.text = "ACADEMIC YEAR: 2024 – 2026"
    p_f.font.name = 'Arial'
    p_f.font.size = Pt(13)
    p_f.font.bold = True
    p_f.font.color.rgb = WHITE
    p_f.alignment = PP_ALIGN.LEFT
    
    # Speaker Notes
    slide1.notes_slide.notes_text_frame.text = (
        "Respected Internal and External Examiners, Project Guide Mr. Shaji Antony, HOD, and Computer Science Faculty, "
        "good morning. I am Jaseema J R, Register Number 65424823003, and I am presenting my MSc Computer Science Project on the "
        "Road Accident Prediction System (AegisDrive AI). This system is a full-stack, machine learning-powered decision support platform "
        "engineered to predict road accident severity risk in real-time and extract hidden environmental hazard correlations "
        "from historical crash databases. Today, I will walk you through the architecture, design, and empirical results of this project."
    )

    # ==================== SLIDE 2: PROJECT OVERVIEW ====================
    slide2 = prs.slides.add_slide(blank_layout)
    set_bg(slide2, LIGHT_GRAY)
    add_header(slide2, "01. PROJECT OVERVIEW")
    
    # 3 Cards mapping project context
    bullets_o1 = [
        "WHO reports approximately 1.19 million lives are lost on roads annually.",
        "Developing nations account for 90% of fatalities with only 60% of vehicles.",
        "Over 150,000 traffic deaths occur annually in India (400+ per day).",
        "National Highways account for 35% of fatal crashes despite being 2% of the network."
    ]
    bullets_o2 = [
        "Road crashes cost nations between 1% and 3% of their annual GDP.",
        "Loss of household breadwinners creates severe family financial trauma.",
        "Heavy strain placed on emergency medical services (EMS) and public healthcare.",
        "Traffic congestion and public infrastructure damage result in severe productivity drain."
    ]
    bullets_o3 = [
        "Legacy statistical sheets provide retrospective counts but no active warnings.",
        "Need a system to instantly evaluate incoming weather, road, and density parameters.",
        "Need to uncover complex multi-factor relationships (e.g. rain + wet roads + fog).",
        "Proactive dispatching of emergency assets can save lives during high-risk events."
    ]
    
    draw_card(slide2, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "Growing Road Safety Crisis", bullets_o1, title_color=DARK_RED)
    draw_card(slide2, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "Socio-Economic Impact", bullets_o2, title_color=DARK_RED)
    draw_card(slide2, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "The Proactive Solution", bullets_o3, title_color=DARK_RED)
    
    slide2.notes_slide.notes_text_frame.text = (
        "We start with the project overview. Global statistics highlight a pressing public safety problem: road traffic collisions "
        "cost approximately 1.19 million lives every year. In India, this drain is massive, with over 150,000 fatalities annually. "
        "National Highways represent the highest risk corridors. Economically, this translates to a 1% to 3% drain on national GDP "
        "through healthcare costs, damage, and loss of productivity. Traditional road safety reviews are reactive—acting only "
        "after a blackspot accumulates collisions. This project introduces AegisDrive AI to address the predictive and correlation deficits "
        "by shifting safety deployment from reactive remediation to proactive, data-driven planning."
    )

    # ==================== SLIDE 3: PROBLEM STATEMENT ====================
    slide3 = prs.slides.add_slide(blank_layout)
    set_bg(slide3, LIGHT_GRAY)
    add_header(slide3, "02. PROBLEM STATEMENT")
    
    bullets_p1 = [
        "Manual Reporting: Physical forms filled at collision sites introduce heavy latency.",
        "Retrospective Reviews: Safety groups analyze legacy spreadsheets months after incidents.",
        "No Predictive Ability: Unable to evaluate active traffic and weather scenarios for safety.",
        "Reactive Response Model: Police patrols and EMS are stationed based on historic counts.",
        "Siloed Systems: Decoupled code structures prevent active sharing of telemetry logs."
    ]
    bullets_p2 = [
        "Automated Processing: Instantly cleans, formats, and imputes incoming CSV telemetry streams.",
        "Supervised Inference: Fits a Random Forest Classifier to score scenario risks in sub-seconds.",
        "Apriori Rule Miner: Converts transactional logs into one-hot boolean matrices for hazard mining.",
        "Command-Center Dashboard: Renders dynamic charts and rules grids for traffic operators.",
        "Resource Deployment: Enables proactive staging of ambulance and police patrols to high-risk zones."
    ]
    
    # Left Card: Existing (White background, Dark Red border)
    draw_card(slide3, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), WHITE, DARK_RED, "Existing System & Limitations", bullets_p1, title_color=DARK_RED)
    
    # Right Card: Proposed (Charcoal background, Amber border, Light text)
    draw_card(slide3, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), CHARCOAL, AMBER, "Proposed AegisDrive AI Platform", bullets_p2, title_color=AMBER, text_color=TEXT_LIGHT)
    
    slide3.notes_slide.notes_text_frame.text = (
        "The problem statement compares the existing system with our proposed solution. The existing safety framework is "
        "hampered by data latency, retrospective analysis, and a reactive model. Collision data is compiled manually, and safety audits "
        "take place months later. It has no capability to predict risks under active weather conditions. "
        "Our proposed system, AegisDrive AI, bridges these gaps. It implements an automated CSV pre-processing pipeline, a supervised "
        "Random Forest Classifier for risk inference, and an unsupervised Apriori engine to extract actionable safety rules. "
        "This allows traffic command centers to deploy emergency responders proactively before crashes occur."
    )

    # ==================== SLIDE 4: PROJECT OBJECTIVES ====================
    slide4 = prs.slides.add_slide(blank_layout)
    set_bg(slide4, LIGHT_GRAY)
    add_header(slide4, "03. PROJECT OBJECTIVES")
    
    # Grid of 6 KPI Cards (3 cols x 2 rows)
    draw_card(slide4, Inches(0.8), Inches(1.8), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Accident Risk Prediction", ["Develop high-precision supervised models.", "Classify multi-dimensional traffic scenarios as HIGH or LOW severity risk in real-time."], font_size=11)
    draw_card(slide4, Inches(4.8), Inches(1.8), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Pattern Discovery", ["Extract latent hazard relationships.", "Isolate joint impacts of environment, roads, and vehicles from historical crash records."], font_size=11)
    draw_card(slide4, Inches(8.8), Inches(1.8), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Data Mining Operations", ["Implement Apriori association algorithms.", "Perform transactional one-hot encoding on SQLite relational database tables."], font_size=11)
    
    draw_card(slide4, Inches(0.8), Inches(4.4), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Interactive Visualization", ["Render live telemetry charts.", "Provide horizontal bars, donut distributions, and searchable rule tables in a dynamic web portal."], font_size=11)
    draw_card(slide4, Inches(4.8), Inches(4.4), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Decision Support System", ["Bridge predictive outputs to operations.", "Provide dispatchers with sub-second probability scores to optimize patrol routing."], font_size=11)
    draw_card(slide4, Inches(8.8), Inches(4.4), Inches(3.6), Inches(2.2), WHITE, BORDER_GRAY, "Safety Enhancement", ["Translate data to infrastructure action.", "Identify specific segments for high-friction overlays and lighting upgrades by PWD and NHAI."], font_size=11)
    
    slide4.notes_slide.notes_text_frame.text = (
        "Here we outline our six primary project objectives. First, we develop a supervised risk prediction engine using Random Forest. "
        "Second, we implement unsupervised pattern discovery to isolate joint hazard factors. Third, we establish automated data mining "
        "operations via one-hot encoding on SQLite tables. Fourth, we build an interactive visualization dashboard using Chart.js and Plotly. "
        "Fifth, we provide actionable decision support to traffic controllers. Sixth, we deliver empirical guidelines to "
        "infrastructure agencies like PWD and NHAI, translating statistical rules into physical road upgrades."
    )

    # ==================== SLIDE 5: LITERATURE SURVEY ====================
    slide5 = prs.slides.add_slide(blank_layout)
    set_bg(slide5, LIGHT_GRAY)
    add_header(slide5, "04. LITERATURE SURVEY & MODEL SELECTION")
    
    # Comparison table
    headers_s5 = ["Technique", "Model Type", "Non-Linear Handling", "Interpretability", "Selection Status & Justification"]
    rows_s5 = [
        ["Linear Regression", "Statistical", "Poor", "High", "Rejected: Assumes linear correlations; fails on complex data."],
        ["Logistic Regression", "Statistical", "Moderate", "High", "Rejected: Prone to underfitting on high dimensions."],
        ["Support Vector Machines", "Machine Learning", "High", "Low", "Rejected: High memory overhead; sensitive to noise."],
        ["Artificial Neural Networks", "Deep Learning", "High", "Extremely Low", "Rejected: High computational latency; black-box opacity."],
        ["Random Forest", "Ensemble ML", "High", "Moderate", "SELECTED: 89.2% precision, splits multi-features, resists overfitting."],
        ["Apriori Algorithm", "Data Mining", "High", "High", "SELECTED: Extracts clean conditional rules (X -> Y) for analysts."]
    ]
    
    # Draw table
    shapes = slide5.shapes
    table_shape = shapes.add_table(len(rows_s5) + 1, len(headers_s5), Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table = table_shape.table
    
    # Style Table headers
    for c_idx, val in enumerate(headers_s5):
        cell = table.cell(0, c_idx)
        cell.text = val
        cell.fill.solid()
        cell.fill.fore_color.rgb = CHARCOAL
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        p.font.name = 'Arial'
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = WHITE
        
    # Style rows
    for r_idx, row_data in enumerate(rows_s5):
        for c_idx, val in enumerate(row_data):
            cell = table.cell(r_idx + 1, c_idx)
            cell.text = val
            cell.fill.solid()
            # Selected models highlighted
            if "SELECTED" in val:
                cell.fill.fore_color.rgb = RGBColor(254, 243, 199) # Light amber background
            elif r_idx % 2 == 1:
                cell.fill.fore_color.rgb = WHITE
            else:
                cell.fill.fore_color.rgb = LIGHT_GRAY
                
            p = cell.text_frame.paragraphs[0]
            p.font.name = 'Arial'
            p.font.size = Pt(10.5)
            p.font.color.rgb = TEXT_DARK
            if "SELECTED" in val:
                p.font.bold = True
                
            if c_idx == 0:
                p.alignment = PP_ALIGN.LEFT
            elif c_idx == len(headers_s5) - 1:
                p.alignment = PP_ALIGN.LEFT
            else:
                p.alignment = PP_ALIGN.CENTER
                
    slide5.notes_slide.notes_text_frame.text = (
        "This slide presents the literature survey and comparative study of techniques. Traditional statistical methods "
        "like Linear and Logistic Regression require normal distributions and linear assumptions, causing underfitting on multi-factor data. "
        "Deep learning models like Neural Networks provide high accuracy but are computationally expensive and act as black boxes. "
        "Therefore, we selected two complementary techniques: the Random Forest Classifier for supervised prediction, "
        "offering high accuracy, overfitting resistance, and sub-second inference, and the Apriori Algorithm for unsupervised data mining, "
        "producing clear, rule-based associations ($X \\Rightarrow Y$) with high interpretability."
    )

    # ==================== SLIDE 6: PROPOSED SYSTEM ====================
    slide6 = prs.slides.add_slide(blank_layout)
    set_bg(slide6, LIGHT_GRAY)
    add_header(slide6, "05. PROPOSED SYSTEM ARCHITECTURE")
    
    bullets_s6 = [
        "Presentation Layer: Responsive frontend designed with HTML5, CSS3, and Bootstrap, loaded dynamically using Jinja2 templates.",
        "Interactive Plots: Renders Horizontal Incident Bars, Weather Pies, and Rule Grids using Chart.js and Plotly.js canvas elements.",
        "Application Layer: Built on Flask Micro-framework, coordinating URL routing, csv uploads, and database parameters.",
        "Inference & Mining: Coordinates RandomForest Classifier predictions and Apriori rule generation on execution threads.",
        "Persistence Layer: Uses SQLite relational engine (`accidents_v2.db`) for transaction logs and serializes ML weights to `model.pkl`."
    ]
    
    # Left Card
    draw_card(slide6, Inches(0.8), Inches(1.8), Inches(5.0), Inches(4.8), WHITE, BORDER_GRAY, "N-Tier Decoupled Architecture", bullets_s6, title_color=DARK_RED, font_size=11)
    
    # Right Image
    add_image_with_border(slide6, Inches(6.2), Inches(1.8), Inches(6.3), Inches(4.8), "system_architecture.png")
    
    slide6.notes_slide.notes_text_frame.text = (
        "Let us examine the Proposed System Architecture. The system is engineered using a decoupled, N-tier model, separating "
        "the presentation layer, application controller, and persistence layer. The Nginx reverse proxy routes HTTPS requests "
        "to a multi-threaded Gunicorn WSGI server. Gunicorn delegates requests to the Flask application router. "
        "The router coordinates inputs to either the ML Inference service (loading serialized weights from model.pkl) "
        "or the Apriori Association Engine (scanning historical relational database logs in SQLite). This decoupled design "
        "ensures database queries remain fast and active even if the ML classifier is undergoing intensive retraining."
    )

    # ==================== SLIDE 7: TECHNOLOGY STACK ====================
    slide7 = prs.slides.add_slide(blank_layout)
    set_bg(slide7, LIGHT_GRAY)
    add_header(slide7, "06. TECHNOLOGY STACK")
    
    # Stacked layers
    draw_card(slide7, Inches(1.5), Inches(1.7), Inches(10.333), Inches(1.5), WHITE, DARK_RED, "Frontend Presentation Layer", [
        "Markup & Layout: HTML5, CSS3, Bootstrap 5 (responsive layouts with modern dashboard aesthetics).",
        "Dynamic Scripting: Vanilla JavaScript, Jinja2 template rendering engine.",
        "Analytics Visuals: Chart.js & Plotly.js (rendering horizontal incident causes, weather pies, and rule grids)."
    ], title_color=DARK_RED, font_size=11)
    
    draw_card(slide7, Inches(1.5), Inches(3.5), Inches(10.333), Inches(1.5), WHITE, DARK_RED, "Application & Analytical Layer", [
        "Programming Language: Python Core (v3.9 - 3.11).",
        "Web Micro-framework: Flask (handling routing, security headers, file uploads, and session alerts).",
        "Machine Learning Library: Scikit-learn (RandomForest Classifier pipeline).",
        "Data Mining Library: Mlxtend (Apriori frequent patterns, association rules metrics)."
    ], title_color=DARK_RED, font_size=11)
    
    draw_card(slide7, Inches(1.5), Inches(5.3), Inches(10.333), Inches(1.5), CHARCOAL, AMBER, "Persistence & Storage Layer", [
        "Relational Engine: SQLite (zero-config, high-integrity single-file relational database).",
        "Database Security: Parameterized SQL inserts in database.py to block SQL Injection vulnerabilities.",
        "Weights Storage: Pickle Serialization (storing fitted classifier coefficients to model.pkl)."
    ], title_color=AMBER, text_color=TEXT_LIGHT, font_size=11)
    
    slide7.notes_slide.notes_text_frame.text = (
        "The technology stack is structured in three logical layers. The Frontend uses HTML, CSS, Bootstrap, and JS, "
        "loading Chart.js and Plotly.js for interactive analytics. The Application Layer uses Python, Flask, Scikit-learn, "
        "and Mlxtend. The Flask gateway manages REST-like URL contracts. The Database Layer uses SQLite and Pickle serialization. "
        "All manual inputs are parameterized inside database.py using SQLite placeholders, preventing SQL Injection risks. "
        "This open-source, lightweight stack ensures high portability across Windows, Linux, and macOS environments."
    )

    # ==================== SLIDE 8: MACHINE LEARNING MODEL ====================
    slide8 = prs.slides.add_slide(blank_layout)
    set_bg(slide8, LIGHT_GRAY)
    add_header(slide8, "07. ML MODEL: RANDOM FOREST CLASSIFIER")
    
    bullets_m1 = [
        "Ensemble Learning: Combines predictions of 100 Decision Trees to minimize variance and outlier noise.",
        "Bootstrap Aggregation: Draws N samples at random with replacement to train individual estimators.",
        "Feature Bagging: Selects a random subset of features at each node split to reduce tree correlation.",
        "Mathematical Objective: Splits nodes by maximizing Information Gain using Gini Impurity (I_G):",
        "    I_G(p) = 1 - ∑(p_i)^2   [p_i is probability of class i]",
        "Probability Voting: Ensemble averages probability scores across all trees: P(Y=1|x) = (1/B) * ∑ P_b(Y=1|x)"
    ]
    bullets_m2 = [
        "Advantage: High accuracy (89.2% precision) and excellent F1 balanced score.",
        "Advantage: High resistance to overfitting via bagging features.",
        "Advantage: Tolerates categorical features without strict normal scaling.",
        "Limitation: Large disk footprint of model.pkl compared to linear models.",
        "Limitation: Reduced interpretability compared to a single decision tree.",
        "Limitation: Higher CPU usage during concurrent predictions across 100 trees."
    ]
    
    draw_card(slide8, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), WHITE, BORDER_GRAY, "Working Principle & Math", bullets_m1, title_color=DARK_RED, font_size=10.5)
    draw_card(slide8, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), WHITE, DARK_RED, "Ensemble Pros & Cons", bullets_m2, title_color=DARK_RED, font_size=11)
    
    slide8.notes_slide.notes_text_frame.text = (
        "Let us review the machine learning methodology. We select the RandomForest Classifier with 100 decision trees. "
        "The model uses Bootstrap Aggregation, or bagging, which draws random samples with replacement, and feature bagging "
        "to reduce correlation between trees. Nodes are split by minimizing Gini Impurity. During inference, "
        "the model calculates the average probability of a high-severity incident across all trees. If this probability is "
        "greater than or equal to 0.5, the system flags a HIGH RISK warning; otherwise, it outputs a LOW RISK classification. "
        "This ensemble structure guarantees precision and guards against overfitting."
    )

    # ==================== SLIDE 9: APRIORI ALGORITHM ====================
    slide9 = prs.slides.add_slide(blank_layout)
    set_bg(slide9, LIGHT_GRAY)
    add_header(slide9, "08. DATA MINING: APRIORI ALGORITHM")
    
    bullets_a1 = [
        "Association Mining: Unsupervised method identifying co-occurrence patterns in historical database tables.",
        "Format: X -> Y  [X: Antecedent (cause), Y: Consequent (result)]",
        "Support: Proportion of transactions containing both X and Y:",
        "    Support(X -> Y) = P(X ∪ Y) = Count(X ∪ Y) / Total Transactions",
        "Confidence: Conditional probability of Y given that X is present:",
        "    Confidence(X -> Y) = P(Y | X) = Support(X ∪ Y) / Support(X)",
        "Lift: Ratio of observed support to expected independence. Lift > 1 indicates positive correlation:",
        "    Lift(X -> Y) = Support(X ∪ Y) / (Support(X) * Support(Y))"
    ]
    bullets_a2 = [
        "Rule Scenario: {Rainy Weather, Wet Highway} -> {High Severity Accident}",
        "Mined Metrics: Support = 18.2%, Confidence = 85.0%, Lift = 2.10",
        "Interpretation: Rainy, wet road crashes occur in 18.2% of logs; if present, the crash has an 85.0% conditional probability of being High Severity (which is 2.1x higher than chance).",
        "Operational Value: Helps NHAI deploy high-friction overlays to wet-risk highways and guides police speed enforcement.",
        "Interface control: Dynamic sidebar inputs allow users to adjust min_support and min_confidence thresholds in real-time."
    ]
    
    draw_card(slide9, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), WHITE, BORDER_GRAY, "Apriori Metrics & Formulations", bullets_a1, title_color=DARK_RED, font_size=10.5)
    draw_card(slide9, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.8), CHARCOAL, AMBER, "Rule Example & Actionable Value", bullets_a2, title_color=AMBER, text_color=TEXT_LIGHT, font_size=10.5)
    
    slide9.notes_slide.notes_text_frame.text = (
        "Here we discuss our unsupervised data mining method, the Apriori algorithm. We define three standard metrics: "
        "Support, which measures itemset frequency; Confidence, representing the conditional probability of the outcome given the antecedent; "
        "and Lift, showing rule strength compared to independent chance. An example rule is: 'Rainy Weather and Wet Highway' "
        "leads to a 'High Severity Accident', with 85% confidence and a lift of 2.1. This means the combination is 2.1 times "
        "more likely to cause a severe crash than a random incident. These rules give infrastructure agencies clear guidelines for upgrades."
    )

    # ==================== SLIDE 10: SYSTEM WORKFLOW ====================
    slide10 = prs.slides.add_slide(blank_layout)
    set_bg(slide10, LIGHT_GRAY)
    add_header(slide10, "09. SYSTEM EXECUTION WORKFLOWS")
    
    bullets_w1 = [
        "Training Pipeline: Safety Analyst uploads CSV -> file extension validated -> numerical features filtered -> missing items imputed via fillna(0) -> fits RandomForest -> serializes model.pkl.",
        "Inference Pipeline: Traffic Officer inputs environmental metrics (weather, road, density) -> system validates and casts to float vectors -> loads model.pkl -> evaluates probability -> outputs risk label.",
        "Mining Pipeline: System queries relational SQLite database -> converts tuples to DataFrame -> maps categorical columns to boolean one-hot matrix -> executes Apriori -> returns top 20 rules."
    ]
    
    draw_card(slide10, Inches(0.8), Inches(1.8), Inches(5.0), Inches(4.8), WHITE, BORDER_GRAY, "Three Integrated Pipelines", bullets_w1, title_color=DARK_RED, font_size=11)
    add_image_with_border(slide10, Inches(6.2), Inches(1.8), Inches(6.3), Inches(4.8), "system_workflow.png")
    
    slide10.notes_slide.notes_text_frame.text = (
        "This slide presents the system workflows. We trace three main execution paths: "
        "First, the Training Path: when an analyst uploads a CSV, the model retraining pipeline cleans and fits a new Random Forest "
        "and overwrites model.pkl. If the upload contains malformed data, a try-except block logs the error and fits a fallback baseline "
        "to maintain service availability. Second, the Prediction Path: the officer inputs variables, and the system runs real-time "
        "inference. Third, the Rule Mining Path: the system pulls rows from SQLite, one-hot encodes them using pd.get_dummies, "
        "runs Apriori, and sorts rules descending by lift."
    )

    # ==================== SLIDE 11: SYSTEM DESIGN ====================
    slide11 = prs.slides.add_slide(blank_layout)
    set_bg(slide11, LIGHT_GRAY)
    add_header(slide11, "10. INTEGRATED SYSTEM DESIGN")
    
    add_image_with_border(slide11, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.2), "system_architecture.png")
    add_image_with_border(slide11, Inches(6.9), Inches(1.8), Inches(5.6), Inches(4.2), "system_workflow.png")
    
    # Caption box
    caption_box = slide11.shapes.add_textbox(Inches(0.8), Inches(6.1), Inches(11.733), Inches(1.0))
    tfc = caption_box.text_frame
    tfc.word_wrap = True
    p_c1 = tfc.paragraphs[0]
    p_c1.text = "Left: Decoupled System Architecture Block Diagram showing layers, reverse proxy, WSGI worker pools, and persistence. Right: Core System Workflow detailing user paths, training, inference, and mining engines."
    p_c1.font.name = 'Arial'
    p_c1.font.size = Pt(11)
    p_c1.font.italic = True
    p_c1.font.color.rgb = TEXT_DARK
    
    slide11.notes_slide.notes_text_frame.text = (
        "Here we show the integrated blueprints of our system, presenting the System Architecture and System Workflow side-by-side. "
        "This details how the physical server layout (reverse proxies, Flask controllers, SQLite files) maps directly onto the operational "
        "workflow. Analysts can see how their CSV uploads trigger retraining, while officers can see how their form inputs load "
        "the serialized weights. This visual mapping emphasizes the modularity, maintainability, and clean separation of concerns "
        "built into the AegisDrive platform."
    )

    # ==================== SLIDE 12: DFD LEVEL 0 ====================
    slide12 = prs.slides.add_slide(blank_layout)
    set_bg(slide12, LIGHT_GRAY)
    add_header(slide12, "11. DATA FLOW: CONTEXT LEVEL (LEVEL 0)")
    
    bullets_dfd0 = [
        "System Boundary: Isolates the AegisDrive platform from external actors and agencies.",
        "External Entity: The Safety Analyst or Traffic Control Officer.",
        "Input Data Streams:",
        "    1. Historical accident datasets (CSV files).",
        "    2. Multi-factor scenario prediction parameters.",
        "    3. Manual incident registration logs.",
        "Output Data Streams:",
        "    1. Color-coded severity risk alerts.",
        "    2. Mined safety association rules tables.",
        "    3. Interactive KPI charts and distributions."
    ]
    
    draw_card(slide12, Inches(0.8), Inches(1.8), Inches(5.0), Inches(4.8), WHITE, BORDER_GRAY, "Context Data Flow (Level 0)", bullets_dfd0, title_color=DARK_RED, font_size=11)
    add_image_with_border(slide12, Inches(6.2), Inches(1.8), Inches(6.3), Inches(4.8), "dfd_level_0.png")
    
    slide12.notes_slide.notes_text_frame.text = (
        "This slide presents the Context level Data Flow Diagram, or DFD Level 0. This diagram defines the boundary of "
        "the AegisDrive AI system, highlighting all data exchanges with external entities. The external entities are the "
        "Safety Analyst and the Traffic Officer. Data flows entering the system include CSV datasets, prediction variables, "
        "and manual incident reports. Outgoing flows returned by the system include severity risk classifications, "
        "mined association rules, and dashboard KPIs. This slide shows the initial intake and output structure of the platform."
    )

    # ==================== SLIDE 13: DFD LEVEL 1 ====================
    slide13 = prs.slides.add_slide(blank_layout)
    set_bg(slide13, LIGHT_GRAY)
    add_header(slide13, "12. DATA FLOW: SUBSYSTEMS LEVEL (LEVEL 1)")
    
    add_image_with_border(slide13, Inches(2.2), Inches(1.6), Inches(8.933), Inches(4.8), "dfd_level_1.png")
    
    caption_box13 = slide13.shapes.add_textbox(Inches(2.2), Inches(6.5), Inches(8.933), Inches(0.7))
    tfc13 = caption_box13.text_frame
    tfc13.word_wrap = True
    p_c13 = tfc13.paragraphs[0]
    p_c13.text = "Subsystems: 1.0 Upload & Preprocess | 2.0 ML Risk Prediction | 3.0 Apriori Rule Mining | 4.0 Ingestion | 5.0 Analytics & Plots. Data Stores: D1 Staging, D2 SQLite DB, D3 model.pkl."
    p_c13.font.name = 'Arial'
    p_c13.font.size = Pt(11)
    p_c13.font.italic = True
    p_c13.font.color.rgb = TEXT_DARK
    
    slide13.notes_slide.notes_text_frame.text = (
        "This is the Level 1 Data Flow Diagram. We break the system down into five functional processes and trace data paths "
        "to and from three persistent data stores. Process 1.0 handles CSV uploads, saving files to D1 (Staging folder) and retraining "
        "the model. Process 2.0 performs ML risk predictions, reading weights from D3 (model.pkl) and committing prediction logs to "
        "D2 (SQLite Database). Process 3.0 handles Apriori rule mining, running transactional selects on D2 to build boolean matrices. "
        "Process 4.0 handles manual log ingestion, committing records to D2. Process 5.0 aggregates database totals to render charts "
        "and tables. This diagram shows the complete data routing logic."
    )

    # ==================== SLIDE 14: DASHBOARD MODULES ====================
    slide14 = prs.slides.add_slide(blank_layout)
    set_bg(slide14, LIGHT_GRAY)
    add_header(slide14, "13. ADMINISTRATIVE DASHBOARD COCKPIT")
    
    bullets_d14 = [
        "Dashboard Home: Displays active KPIs (total accidents, high-severity cases, active sensors) along with cause bars and weather charts.",
        "Upload Panel: Drag-and-drop CSV interface showing upload status and model training success banners.",
        "Prediction Form: Form containing dropdown menus for weather, road type, time of day, vehicle class, and traffic density.",
        "Mining Portal: Configures support and confidence thresholds and displays mined rules sorted by confidence.",
        "Add Data Form: Form with parameterized fields allowing officers to manually register incident records."
    ]
    
    draw_card(slide14, Inches(0.8), Inches(1.8), Inches(5.0), Inches(4.8), WHITE, BORDER_GRAY, "Responsive Dashboard Modules", bullets_d14, title_color=DARK_RED, font_size=11)
    
    # Grid of mockups on the right
    add_image_with_border(slide14, Inches(6.2), Inches(1.8), Inches(6.3), Inches(2.3), "dashboard_home.png")
    add_image_with_border(slide14, Inches(6.2), Inches(4.3), Inches(6.3), Inches(2.3), "upload_dataset.png")
    
    slide14.notes_slide.notes_text_frame.text = (
        "Here we present the visual screens of the AegisDrive AI administrative dashboard. The system features a responsive "
        "dark sidebar that lets users toggle between modules. The right side shows two key modules: "
        "First, Dashboard Home, which displays live safety widgets and summary charts. Second, the Upload Module, featuring "
        "a file dropzone and a Retrain button. Dynamic alerts notify users when a dataset has been successfully processed, "
        "providing a clean, interactive workflow for operators."
    )

    # ==================== SLIDE 15: RESULTS ====================
    slide15 = prs.slides.add_slide(blank_layout)
    set_bg(slide15, LIGHT_GRAY)
    add_header(slide15, "14. EMPIRICAL BENCHMARKS & TESTING RESULTS")
    
    # Left Results card
    card_res = slide15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.0), Inches(4.8))
    card_res.fill.solid()
    card_res.fill.fore_color.rgb = WHITE
    card_res.line.color.rgb = DARK_RED
    card_res.line.width = Pt(1.5)
    
    tf_res = card_res.text_frame
    tf_res.word_wrap = True
    tf_res.margin_left = Inches(0.2)
    tf_res.margin_right = Inches(0.2)
    tf_res.margin_top = Inches(0.2)
    tf_res.margin_bottom = Inches(0.2)
    
    p_res1 = tf_res.paragraphs[0]
    p_res1.text = "Inference Classification Accuracy"
    p_res1.font.name = 'Arial'
    p_res1.font.size = Pt(13)
    p_res1.font.bold = True
    p_res1.font.color.rgb = TEXT_DARK
    
    p_res2 = tf_res.add_paragraph()
    p_res2.text = "89.2%"
    p_res2.font.name = 'Arial'
    p_res2.font.size = Pt(44)
    p_res2.font.bold = True
    p_res2.font.color.rgb = DARK_RED
    p_res2.space_after = Pt(10)
    
    p_res3 = tf_res.add_paragraph()
    p_res3.text = "System Performance Metrics:"
    p_res3.font.name = 'Arial'
    p_res3.font.size = Pt(13)
    p_res3.font.bold = True
    p_res3.font.color.rgb = CHARCOAL
    
    bullets_res = [
        "Inference Latency: 85 ms average under 100 concurrent requests.",
        "Apriori Rule Mining: 0.45 seconds on 1,000 transaction rows.",
        "Database Write Commit: 12 ms average.",
        "Unit & Integration Tests: 100% components verified and passed."
    ]
    for b in bullets_res:
        p_b = tf_res.add_paragraph()
        p_b.text = "• " + b
        p_b.font.name = 'Arial'
        p_b.font.size = Pt(11)
        p_b.font.color.rgb = TEXT_DARK
        p_b.space_after = Pt(4)
        
    # Right Column Mockups
    add_image_with_border(slide15, Inches(6.2), Inches(1.8), Inches(6.3), Inches(2.3), "charts.png")
    add_image_with_border(slide15, Inches(6.2), Inches(4.3), Inches(6.3), Inches(2.3), "prediction_results.png")
    
    slide15.notes_slide.notes_text_frame.text = (
        "This slide reviews our empirical testing results. During evaluation, our RandomForest Classifier achieved a high classification "
        "precision of 89.2% on cross-validated datasets. Performance benchmarks show the system is ready for real-time operations: "
        "inference latency averages 85 milliseconds, database write transactions commit in 12 milliseconds, and rule mining "
        "executes in 0.45 seconds. The right side shows our Plotly charts dashboard and a mock prediction output displaying "
        "a red HIGH SEVERITY risk warning. The full testing suite passed, verifying system stability."
    )

    # ==================== SLIDE 16: END USERS & BENEFITS ====================
    slide16 = prs.slides.add_slide(blank_layout)
    set_bg(slide16, LIGHT_GRAY)
    add_header(slide16, "15. STAKEHOLDER ECOSYSTEM & BENEFITS")
    
    bullets_u1 = [
        "Proactive Patrols: Deploy speed enforcement patrols to high-risk areas during storms.",
        "Data-driven Traffic Laws: Adjust speed limits and rules based on primary cause distributions."
    ]
    bullets_u2 = [
        "Structural Upgrades: Target curves and road segments requiring friction overlays.",
        "Lighting & Drainage: Schedule structural improvements at sections flagged by safety rules."
    ]
    bullets_u3 = [
        "Ambulance Staging: Station rescue vehicles near hazard corridors during peak hours.",
        "Academic Safety Studies: Provide researchers with clean datasets for driving behavior models."
    ]
    
    draw_card(slide16, Inches(0.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "Traffic Police & Transport Dept", bullets_u1, title_color=DARK_RED, font_size=11)
    draw_card(slide16, Inches(4.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "PWD & NHAI Agencies", bullets_u2, title_color=DARK_RED, font_size=11)
    draw_card(slide16, Inches(8.8), Inches(1.8), Inches(3.6), Inches(4.8), WHITE, BORDER_GRAY, "EMS, Municipalities & Researchers", bullets_u3, title_color=DARK_RED, font_size=11)
    
    slide16.notes_slide.notes_text_frame.text = (
        "We map our primary end-users and stakeholders to their operational benefits. Traffic Police use risk scores to "
        "target patrols during weather events. Infrastructure teams (PWD and NHAI) use mined rules to identify segments "
        "requiring high-friction overlays or lighting upgrades. Emergency Medical Services use predictive hotspots to "
        "station ambulance crews during peak hours, reducing rescue response times. This shows how AegisDrive AI "
        "provides direct value to the entire safety ecosystem."
    )

    # ==================== SLIDE 17: FUTURE ENHANCEMENTS ====================
    slide17 = prs.slides.add_slide(blank_layout)
    set_bg(slide17, LIGHT_GRAY)
    add_header(slide17, "16. FUTURE ROADMAP & ENHANCEMENTS")
    
    # 4 cards representing the roadmap timeline
    draw_card(slide17, Inches(0.8), Inches(2.0), Inches(2.6), Inches(4.4), WHITE, BORDER_GRAY, "01\nGIS Spatial Mapping", [
        "Integrate Mapbox or Leaflet coordinates.",
        "Display accident hotspots on interactive spatial maps.",
        "Help police visualize high-risk crash clusters dynamically."
    ], title_color=DARK_RED, font_size=10.5)
    
    draw_card(slide17, Inches(3.8), Inches(2.0), Inches(2.6), Inches(4.4), WHITE, BORDER_GRAY, "02\nLive Traffic & IoT", [
        "Connect live traffic feeds from Google Maps API.",
        "Integrate with IoT cameras and weather stations.",
        "Trigger warnings on highway signboards automatically."
    ], title_color=DARK_RED, font_size=10.5)
    
    draw_card(slide17, Inches(6.8), Inches(2.0), Inches(2.6), Inches(4.4), WHITE, BORDER_GRAY, "03\nDeep Learning MLP", [
        "Implement Multi-Layer Perceptrons (MLP).",
        "Train RNNs for sequence forecasting on traffic flow.",
        "Enhance classification accuracy past 90%."
    ], title_color=DARK_RED, font_size=10.5)
    
    draw_card(slide17, Inches(9.8), Inches(2.0), Inches(2.6), Inches(4.4), CHARCOAL, AMBER, "04\nCloud Scaling", [
        "Package platform in Docker containers.",
        "Deploy to Kubernetes clusters on AWS/Azure.",
        "Support concurrent access for regional control rooms."
    ], title_color=AMBER, text_color=TEXT_LIGHT, font_size=10.5)
    
    # Draw horizontal timeline connector lines
    line1 = slide17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.4), Inches(4.0), Inches(0.4), Inches(0.04))
    line1.fill.solid()
    line1.fill.fore_color.rgb = DARK_RED
    line1.line.color.rgb = DARK_RED
    
    line2 = slide17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.4), Inches(4.0), Inches(0.4), Inches(0.04))
    line2.fill.solid()
    line2.fill.fore_color.rgb = DARK_RED
    line2.line.color.rgb = DARK_RED
    
    line3 = slide17.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(9.4), Inches(4.0), Inches(0.4), Inches(0.04))
    line3.fill.solid()
    line3.fill.fore_color.rgb = AMBER
    line3.line.color.rgb = AMBER
    
    slide17.notes_slide.notes_text_frame.text = (
        "Looking ahead, we have established a clear four-phase development roadmap. Phase 1 integrates Leaflet or OpenStreetMap "
        "to display accident hotspots on interactive maps. Phase 2 connects live traffic feeds to trigger "
        "warnings on highway signboards. Phase 3 implements Deep Learning models like MLP or RNNs to improve accuracy. "
        "Phase 4 packages the platform in Docker containers for deployment to cloud clusters using Kubernetes, "
        "providing a scalable smart-city transit grid solution."
    )

    # ==================== SLIDE 18: CONCLUSION & THANK YOU ====================
    slide18 = prs.slides.add_slide(blank_layout)
    set_bg(slide18, CHARCOAL)
    
    # Left accent bar
    left_accent18 = slide18.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.4), Inches(7.5))
    left_accent18.fill.solid()
    left_accent18.fill.fore_color.rgb = DARK_RED
    left_accent18.line.color.rgb = DARK_RED
    
    top_accent18 = slide18.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.4), Inches(0), Inches(12.933), Inches(0.1))
    top_accent18.fill.solid()
    top_accent18.fill.fore_color.rgb = AMBER
    top_accent18.line.color.rgb = AMBER
    
    # Centered Thank You text
    t_box18 = slide18.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(2.0))
    tf18 = t_box18.text_frame
    tf18.word_wrap = True
    p18_1 = tf18.paragraphs[0]
    p18_1.text = "THANK YOU"
    p18_1.font.name = 'Arial'
    p18_1.font.size = Pt(54)
    p18_1.font.bold = True
    p18_1.font.color.rgb = WHITE
    p18_1.alignment = PP_ALIGN.CENTER
    p18_1.space_after = Pt(6)
    
    p18_2 = tf18.add_paragraph()
    p18_2.text = "QUESTIONS & ACADEMIC DISCUSSION"
    p18_2.font.name = 'Arial'
    p18_2.font.size = Pt(22)
    p18_2.font.bold = True
    p18_2.font.color.rgb = AMBER
    p18_2.alignment = PP_ALIGN.CENTER
    
    # Accomplishments summary card
    summary_bullets = [
        "Proactive Decision Support: Successfully designed and implemented a full-stack Flask/SQLite platform.",
        "ML Inference Precision: Random Forest Classifier achieves 89.2% precision for real-time hazard scoring.",
        "Apriori Rule Mining: Extracts clear, conditional association rules to guide infrastructure upgrades.",
        "System Verification: High stability and low latency (85 ms inference) confirmed through rigorous testing."
    ]
    
    draw_card(slide18, Inches(1.5), Inches(3.8), Inches(10.333), Inches(2.8), RGBColor(31, 41, 55), DARK_RED, "Project Achievements Summary", summary_bullets, title_color=WHITE, text_color=TEXT_LIGHT, font_size=12)
    
    slide18.notes_slide.notes_text_frame.text = (
        "In conclusion, the 'Road Accident Prediction System' has been successfully designed, implemented, and verified, "
        "fulfilling all of its academic and technical objectives. We have built an open-source, full-stack platform that delivers "
        "89.2% classification precision and uncovers hidden hazard correlations. I thank the examiners, HOD, guide, "
        "and faculty for their time and guidance. I now open the floor for questions and academic discussion."
    )

    # Save presentation
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(BASE_DIR, "Road_Accident_Prediction_System_Presentation.pptx")
    print(f"Saving presentation to: {output_path}")
    prs.save(output_path)
    print("Presentation created successfully!")

if __name__ == '__main__':
    main()
