import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Set directory paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "images")
os.makedirs(IMG_DIR, exist_ok=True)

# Helper function to create standard figure
def get_clean_ax(figsize=(10, 6)):
    fig, ax = plt.subplots(figsize=figsize, dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    return fig, ax

# Helper function to draw a rounded box
def draw_box(ax, x, y, w, h, text, fc='#1e293b', ec='#334155', text_color='white', font_size=10, bold=False):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1", fc=fc, ec=ec, lw=1.5)
    ax.add_patch(rect)
    weight = 'bold' if bold else 'normal'
    ax.text(x + w/2.0, y + h/2.0, text, ha='center', va='center', color=text_color, fontsize=font_size, weight=weight, wrap=True)

# Helper to draw a circle
def draw_circle(ax, x, y, r, text, fc='#0284c7', ec='#0369a1', text_color='white', font_size=10):
    circle = patches.Circle((x, y), r, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(circle)
    ax.text(x, y, text, ha='center', va='center', color=text_color, fontsize=font_size, weight='bold', wrap=True)

# Helper to draw diamond (decision node)
def draw_diamond(ax, x, y, w, h, text, fc='#b45309', ec='#78350f', text_color='white', font_size=9):
    pts = np.array([[x, y+h/2.0], [x+w/2.0, y+h], [x+w, y+h/2.0], [x+w/2.0, y]])
    poly = patches.Polygon(pts, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(poly)
    ax.text(x + w/2.0, y + h/2.0, text, ha='center', va='center', color=text_color, fontsize=font_size, weight='bold', wrap=True)

# Helper to draw a directed line/arrow
def draw_arrow(ax, x1, y1, x2, y2, text="", text_offset=(0, 0.1), color='#475569', lw=1.5, connectionstyle=None):
    dx = x2 - x1
    dy = y2 - y1
    if connectionstyle:
        arrow = patches.FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=15, fc=color, ec=color, lw=lw, connectionstyle=connectionstyle)
    else:
        arrow = patches.FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>', mutation_scale=15, fc=color, ec=color, lw=lw)
    ax.add_patch(arrow)
    if text:
        ax.text(x1 + dx/2.0 + text_offset[0], y1 + dy/2.0 + text_offset[1], text, ha='center', va='center', color='#334155', fontsize=8)

# Helper to draw database cylinder
def draw_db(ax, x, y, w, h, text, fc='#0f766e', ec='#115e59', text_color='white', font_size=10):
    rect = patches.Rectangle((x, y + h*0.1), w, h*0.8, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(rect)
    ellipse_bottom = patches.Ellipse((x + w/2.0, y + h*0.1), w, h*0.2, fc=fc, ec=ec, lw=1.5)
    ellipse_top = patches.Ellipse((x + w/2.0, y + h*0.9), w, h*0.2, fc=fc, ec=ec, lw=1.5)
    ax.add_patch(ellipse_bottom)
    ax.add_patch(ellipse_top)
    ax.text(x + w/2.0, y + h/2.0, text, ha='center', va='center', color=text_color, fontsize=font_size, weight='bold', wrap=True)

# ==================== 1. SYSTEM ARCHITECTURE ====================
def gen_sys_arch():
    fig, ax = get_clean_ax()
    ax.text(5, 5.7, "Road Accident Prediction System - System Architecture", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Client Layer
    draw_box(ax, 0.5, 4.2, 2.0, 1.0, "Client Browser\n(Dashboard UI\nHTML/CSS/JS)", fc='#3b82f6')
    
    # Web / Proxy Layer
    draw_box(ax, 3.5, 4.2, 2.0, 1.0, "Reverse Proxy\n(Nginx Gateway\n& WSGI Server)", fc='#1e3a8a')
    
    # Application Server Layer
    draw_box(ax, 6.5, 3.5, 3.0, 2.0, "Flask App Server\n\n- Routing Gateway\n- Ingestion Controller\n- Session Handler", fc='#0f172a')
    
    # Analytical Layer
    draw_box(ax, 6.5, 0.8, 3.0, 2.0, "Machine Learning Engine\n(ml_model.py)\n\n- RandomForest Inference\n- Apriori Association", fc='#4f46e5')
    
    # DB Layer
    draw_db(ax, 3.5, 0.8, 2.0, 1.2, "Relational DB\n(accidents_v2.db\nSQLite)")
    
    # File Storage
    draw_box(ax, 0.5, 0.8, 2.0, 1.2, "Model Weights\n(model.pkl\nSerialized state)", fc='#7c2d12')
    
    # Connections
    draw_arrow(ax, 2.6, 4.7, 3.4, 4.7, "HTTPS")
    draw_arrow(ax, 3.4, 4.7, 2.6, 4.7)
    
    draw_arrow(ax, 5.6, 4.7, 6.4, 4.7, "uWSGI")
    draw_arrow(ax, 6.4, 4.7, 5.6, 4.7)
    
    draw_arrow(ax, 8.0, 3.4, 8.0, 2.9, "Function Calls")
    draw_arrow(ax, 8.0, 2.9, 8.0, 3.4)
    
    draw_arrow(ax, 6.4, 1.4, 5.6, 1.4, "SQL Queries")
    draw_arrow(ax, 5.6, 1.4, 6.4, 1.4)
    
    draw_arrow(ax, 1.5, 2.1, 1.5, 4.1, "Model Data")
    draw_arrow(ax, 6.4, 1.8, 2.6, 1.8, "Load/Save weights")
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "system_architecture.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 2. SYSTEM WORKFLOW ====================
def gen_sys_workflow():
    fig, ax = get_clean_ax()
    ax.text(5, 5.7, "Road Accident Prediction System - System Workflow", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    draw_box(ax, 0.5, 4.5, 1.8, 0.8, "User Accesses\nDashboard Portal", fc='#10b981')
    draw_diamond(ax, 2.8, 4.2, 2.0, 1.4, "Select Action")
    
    # Path A: Prediction
    draw_box(ax, 5.2, 4.8, 2.0, 0.8, "Input Features\n& Submit Form", fc='#0284c7')
    draw_box(ax, 7.7, 4.8, 1.8, 0.8, "Execute Random Forest\nPredict Severity", fc='#4f46e5')
    
    # Path B: CSV Upload & Retraining
    draw_box(ax, 3.0, 2.2, 1.6, 0.8, "Upload CSV file", fc='#b45309')
    draw_box(ax, 3.0, 0.6, 1.6, 0.8, "Retrain RF Model\n& Update weights", fc='#7c2d12')
    
    # Path C: Association Mining
    draw_box(ax, 5.2, 3.2, 2.0, 0.8, "Request Association\nRule Mining", fc='#0f766e')
    draw_box(ax, 7.7, 3.2, 1.8, 0.8, "Run Apriori Matrix\nGenerate Rules", fc='#2563eb')
    
    # Connections
    draw_arrow(ax, 2.4, 4.9, 2.7, 4.9)
    
    # Arrow to Prediction
    draw_arrow(ax, 4.8, 4.9, 5.1, 4.9, "Predict")
    draw_arrow(ax, 7.3, 5.2, 7.6, 5.2)
    
    # Arrow to Rules
    draw_arrow(ax, 3.8, 4.1, 5.1, 3.6, "Mine Rules")
    draw_arrow(ax, 7.3, 3.6, 7.6, 3.6)
    
    # Arrow to Upload
    draw_arrow(ax, 3.8, 4.1, 3.8, 3.1, "Upload CSV")
    draw_arrow(ax, 3.8, 2.1, 3.8, 1.5)
    
    # Back to output / dashboard
    draw_box(ax, 7.7, 0.6, 1.8, 0.8, "Render Output\n& Update KPIs", fc='#10b981')
    draw_arrow(ax, 8.6, 4.7, 8.6, 4.1)
    draw_arrow(ax, 8.6, 3.1, 8.6, 1.5)
    draw_arrow(ax, 3.8, 0.5, 7.6, 1.0)
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "system_workflow.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 3. DFD LEVEL 0 (CONTEXT) ====================
def gen_dfd_level_0():
    fig, ax = get_clean_ax()
    ax.text(5, 5.5, "Data Flow Diagram (DFD Level 0) - Context Diagram", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Entity
    draw_box(ax, 0.5, 2.0, 2.2, 1.8, "Safety Analyst / \nTraffic Officer\n(External Entity)", fc='#1e293b', ec='#3b82f6', bold=True)
    
    # Process
    draw_circle(ax, 5.0, 2.9, 1.3, "0.0\nRoad Accident\nPrediction\nSystem")
    
    # Flows
    draw_arrow(ax, 2.8, 3.6, 3.7, 3.6, "1. CSV Telemetry File")
    draw_arrow(ax, 2.8, 3.1, 3.7, 3.1, "2. Prediction Attributes")
    draw_arrow(ax, 2.8, 2.6, 3.7, 2.6, "3. Manual Incident Logs")
    
    draw_arrow(ax, 3.7, 2.1, 2.8, 2.1, "4. Mined Safety Rules")
    draw_arrow(ax, 3.7, 1.6, 2.8, 1.6, "5. Accident Risk Severity")
    draw_arrow(ax, 3.7, 1.1, 2.8, 1.1, "6. Live KPI Analytics")
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "dfd_level_0.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 4. DFD LEVEL 1 ====================
def gen_dfd_level_1():
    fig, ax = get_clean_ax(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.text(6.0, 7.6, "Data Flow Diagram (DFD Level 1) - Complete Loop", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # External Entities
    draw_box(ax, 0.5, 4.2, 1.8, 1.2, "Safety Analyst\n(External Entity)", fc='#1e293b', ec='#3b82f6', bold=True)
    draw_box(ax, 9.7, 1.0, 1.8, 1.2, "Traffic Officer\n(External Entity)", fc='#1e293b', ec='#10b981', bold=True)
    
    # Processes (Circles)
    draw_circle(ax, 4.5, 6.4, 0.7, "1.0\nUpload &\nPreprocess")
    draw_circle(ax, 4.5, 4.4, 0.7, "2.0\nML Risk\nPrediction")
    draw_circle(ax, 4.5, 2.4, 0.7, "3.0\nApriori\nRule Mining")
    draw_circle(ax, 8.0, 5.4, 0.7, "4.0\nData\nIngestion")
    draw_circle(ax, 8.0, 2.4, 0.7, "5.0\nAnalytics &\nPlots")
    
    # Data Stores
    draw_box(ax, 7.1, 6.9, 1.8, 0.6, "D1: Upload Folder", fc='#7c2d12')
    draw_db(ax, 10.3, 3.4, 1.2, 1.2, "D2: SQLite\nDB")
    draw_box(ax, 0.5, 6.8, 1.8, 0.6, "D3: model.pkl", fc='#b45309')
    
    # Connections for Safety Analyst (Entity 1)
    # Upload CSV
    draw_arrow(ax, 2.1, 5.4, 3.9, 6.2, "Upload CSV", text_offset=(-0.2, 0.15))
    draw_arrow(ax, 3.8, 6.0, 2.0, 5.2, "Upload Status", text_offset=(0.2, -0.15))
    
    # Risk Prediction
    draw_arrow(ax, 2.3, 4.7, 3.8, 4.6, "Scenario Params", text_offset=(0.0, 0.1))
    draw_arrow(ax, 3.8, 4.2, 2.3, 4.3, "Prediction Risk", text_offset=(0.0, -0.1))
    
    # Rule Mining
    draw_arrow(ax, 2.3, 4.4, 3.9, 2.9, "Request Apriori", text_offset=(0.2, 0.15))
    draw_arrow(ax, 3.8, 2.7, 2.1, 4.2, "Mined Rules Grid", text_offset=(-0.2, -0.15))
    
    # Connections for Traffic Officer (Entity 2)
    # Manual Ingestion
    draw_arrow(ax, 10.0, 2.2, 8.5, 4.9, "Manual logs", text_offset=(0.1, 0.1))
    draw_arrow(ax, 8.7, 5.1, 10.2, 2.2, "Confirm Saved", text_offset=(-0.1, -0.1), connectionstyle="arc3,rad=-0.1")
    
    # View Dashboard / KPIs
    draw_arrow(ax, 9.7, 1.8, 8.7, 2.2, "Request KPIs", text_offset=(0.0, 0.1))
    draw_arrow(ax, 8.7, 2.0, 9.7, 1.5, "Dashboard KPIs", text_offset=(0.0, -0.1))
    
    # D1 Storage: Upload & Preprocess bidirectional flows
    draw_arrow(ax, 5.2, 6.5, 7.1, 7.0, "Save Raw CSV", text_offset=(0.0, 0.1))
    draw_arrow(ax, 7.1, 7.2, 5.1, 6.7, "Read CSV", text_offset=(0.0, -0.1))
    
    # D3 model.pkl Flows
    draw_arrow(ax, 3.8, 6.4, 2.3, 6.9, "Train & Save", text_offset=(0.0, 0.1))
    draw_arrow(ax, 1.4, 6.8, 3.8, 4.6, "Load weights", text_offset=(0.0, 0.1))
    
    # SQL DB Ingestion (Write / Read)
    # Process 4 writes to DB
    draw_arrow(ax, 8.7, 5.3, 10.3, 4.2, "SQL Write", text_offset=(0.0, 0.1))
    # Process 5 reads from DB
    draw_arrow(ax, 10.3, 3.8, 8.7, 2.6, "Fetch Data", text_offset=(0.0, -0.1))
    # Process 3 reads from DB
    draw_arrow(ax, 10.3, 3.6, 5.1, 2.5, "Fetch Data", text_offset=(0.0, -0.15), connectionstyle="arc3,rad=-0.25")
    
    # Prediction logging (Process 2 writes to DB)
    draw_arrow(ax, 5.2, 4.4, 10.3, 4.0, "Log Prediction", text_offset=(0.0, 0.1))
    
    # Model retraining fetch (Process 1 reads from DB)
    draw_arrow(ax, 10.3, 4.4, 5.1, 6.6, "Fetch Training Data", text_offset=(0.0, 0.15), connectionstyle="arc3,rad=0.25")
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "dfd_level_1.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 5. DFD LEVEL 2 ====================
def gen_dfd_level_2():
    fig, ax = get_clean_ax(figsize=(11, 7))
    ax.text(5.5, 6.6, "DFD Level 2 - Subsystems with Entity & Store Interlocking", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Subsystem A: Inference
    ax.text(2.7, 6.1, "Predictive Inference Subsystem (2.0)", fontsize=11, weight='bold', color='#3b82f6')
    draw_box(ax, 0.2, 5.3, 1.4, 0.6, "User Client\n(Entity)", fc='#1e293b', ec='#3b82f6')
    
    draw_box(ax, 0.2, 4.2, 1.5, 0.7, "Form Parameters\n(Inputs)", fc='#475569')
    draw_box(ax, 2.2, 4.2, 1.6, 0.7, "Verify Types\n& Float Cast", fc='#0f766e')
    draw_box(ax, 4.2, 4.2, 1.6, 0.7, "Check Model & \nLoad Weights", fc='#4f46e5')
    
    # Connect model store (Completeness check)
    draw_box(ax, 4.2, 5.3, 1.6, 0.5, "D3: model.pkl\n(Data Store)", fc='#b45309')
    draw_arrow(ax, 5.0, 5.3, 5.0, 4.9, "Load state")
    
    draw_diamond(ax, 6.2, 3.9, 1.6, 1.3, "Class Probability\n>= 0.5")
    draw_box(ax, 8.2, 4.7, 1.5, 0.7, "HIGH RISK\n(Red Flag)", fc='#ef4444')
    draw_box(ax, 8.2, 3.6, 1.5, 0.7, "LOW RISK\n(Green Flag)", fc='#22c55e')
    
    # Connect Entity and flows
    draw_arrow(ax, 0.9, 5.3, 0.9, 4.9, "Trigger scenario")
    draw_arrow(ax, 1.7, 4.5, 2.1, 4.5)
    draw_arrow(ax, 3.8, 4.5, 4.1, 4.5)
    draw_arrow(ax, 5.8, 4.5, 6.1, 4.5)
    draw_arrow(ax, 7.8, 4.5, 8.1, 4.9, "Yes")
    draw_arrow(ax, 7.8, 4.3, 8.1, 3.8, "No")
    
    # Return to entity
    draw_arrow(ax, 8.9, 5.4, 1.6, 5.6, "Display Severity Label")
    
    # Subsystem B: Apriori
    ax.text(2.7, 2.8, "Apriori Rule Mining Subsystem (3.0)", fontsize=11, weight='bold', color='#10b981')
    draw_box(ax, 0.2, 2.0, 1.4, 0.6, "User Client\n(Entity)", fc='#1e293b', ec='#10b981')
    
    draw_db(ax, 0.2, 0.8, 1.4, 1.0, "D2: SQLite\nDatabase")
    draw_box(ax, 2.2, 0.8, 1.6, 0.8, "Load to pandas\n& Align Columns", fc='#475569')
    draw_box(ax, 4.2, 0.8, 1.6, 0.8, "One-Hot Encode\n(pd.get_dummies)", fc='#b45309')
    draw_box(ax, 6.2, 0.8, 1.6, 0.8, "Generate Frequent\nItemsets (Support)", fc='#0f766e')
    draw_box(ax, 8.2, 0.8, 1.6, 0.8, "Mine Rules &\nSort by Lift", fc='#7c2d12')
    
    # Rule mining flows complete loop
    draw_arrow(ax, 0.9, 2.0, 2.2, 1.4, "min_support threshold")
    draw_arrow(ax, 1.6, 1.3, 2.1, 1.3)
    draw_arrow(ax, 3.8, 1.3, 4.1, 1.3)
    draw_arrow(ax, 5.8, 1.3, 6.1, 1.3)
    draw_arrow(ax, 7.8, 1.3, 8.1, 1.3)
    
    # Output rule grid loop
    draw_arrow(ax, 9.0, 1.6, 1.6, 2.2, "Mined Safety Rules (Table)")
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "dfd_level_2.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 6. USE CASE DIAGRAM ====================
def gen_use_case():
    fig, ax = get_clean_ax(figsize=(10, 7))
    ax.text(5, 6.6, "UML Use Case Diagram", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # System boundary box
    rect = patches.Rectangle((2.5, 0.3), 5.0, 5.9, fill=False, ec='#475569', lw=2)
    ax.add_patch(rect)
    ax.text(5, 5.9, "Road Accident Prediction System", ha='center', fontsize=10, weight='bold', color='#475569')
    
    # Actors
    # Actor 1: Safety Analyst
    ax.plot([1.0, 1.0], [4.5, 4.9], color='black', lw=2)
    ax.plot([0.8, 1.2], [4.7, 4.7], color='black', lw=2)
    ax.plot([0.8, 1.0], [4.0, 4.5], color='black', lw=2)
    ax.plot([1.2, 1.0], [4.0, 4.5], color='black', lw=2)
    circle1 = patches.Circle((1.0, 5.1), 0.2, fc='white', ec='black', lw=2)
    ax.add_patch(circle1)
    ax.text(1.0, 3.6, "Safety Analyst", ha='center', va='center', weight='bold')
    
    # Actor 2: Traffic Control Officer
    ax.plot([9.0, 9.0], [2.5, 2.9], color='black', lw=2)
    ax.plot([8.8, 9.2], [2.7, 2.7], color='black', lw=2)
    ax.plot([8.8, 9.0], [2.0, 2.5], color='black', lw=2)
    ax.plot([9.2, 9.0], [2.0, 2.5], color='black', lw=2)
    circle2 = patches.Circle((9.0, 3.1), 0.2, fc='white', ec='black', lw=2)
    ax.add_patch(circle2)
    ax.text(9.0, 1.6, "Traffic Officer", ha='center', va='center', weight='bold')
    
    # Use cases
    draw_box(ax, 3.8, 5.0, 2.4, 0.6, "UC1: Upload CSV Dataset", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    draw_box(ax, 3.8, 4.2, 2.4, 0.6, "UC2: Train Random Forest", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    draw_box(ax, 3.8, 3.4, 2.4, 0.6, "UC3: Predict Hazard Severity", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    draw_box(ax, 3.8, 2.6, 2.4, 0.6, "UC4: Mine Association Rules", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    draw_box(ax, 3.8, 1.8, 2.4, 0.6, "UC5: Ingest Manual Data", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    draw_box(ax, 3.8, 1.0, 2.4, 0.6, "UC6: View Safety KPIs & Plots", fc='#f1f5f9', ec='#1e293b', text_color='black', font_size=9)
    
    # Associations
    ax.plot([1.2, 3.8], [4.5, 5.3], color='#3b82f6', linestyle='-', lw=1.5)
    ax.plot([1.2, 3.8], [4.5, 4.5], color='#3b82f6', linestyle='-', lw=1.5)
    ax.plot([1.2, 3.8], [4.5, 3.7], color='#3b82f6', linestyle='-', lw=1.5)
    ax.plot([1.2, 3.8], [4.5, 2.9], color='#3b82f6', linestyle='-', lw=1.5)
    ax.plot([1.2, 3.8], [4.5, 1.3], color='#3b82f6', linestyle='-', lw=1.5)
    
    # Traffic officer lines
    ax.plot([8.8, 6.2], [2.5, 3.7], color='#10b981', linestyle='-', lw=1.5)
    ax.plot([8.8, 6.2], [2.5, 2.1], color='#10b981', linestyle='-', lw=1.5)
    ax.plot([8.8, 6.2], [2.5, 1.3], color='#10b981', linestyle='-', lw=1.5)
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "use_case.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 7. ACTIVITY DIAGRAM ====================
def gen_activity_diagram():
    fig, ax = get_clean_ax(figsize=(9, 7))
    ax.text(4.5, 6.6, "UML Activity Diagram - Dataset Training Pipeline", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Start node
    start = patches.Circle((4.5, 6.0), 0.15, fc='black', ec='black')
    ax.add_patch(start)
    
    # Activities
    draw_box(ax, 3.3, 4.8, 2.4, 0.7, "Upload Accident CSV", fc='#475569')
    draw_diamond(ax, 3.5, 3.5, 2.0, 1.0, "Check File Extension")
    
    draw_box(ax, 6.2, 3.6, 2.0, 0.7, "Flash Warning Alert", fc='#ef4444')
    draw_box(ax, 3.2, 2.2, 2.6, 0.7, "Load DataFrame &\nTrain Random Forest Classifier", fc='#4f46e5')
    
    draw_diamond(ax, 3.6, 1.0, 1.8, 0.9, "Fit Successful?")
    draw_box(ax, 0.5, 1.1, 2.0, 0.7, "Load Fallback Baseline", fc='#b45309')
    
    # End node
    end_outer = patches.Circle((4.5, 0.3), 0.18, fc='white', ec='black', lw=1.5)
    end_inner = patches.Circle((4.5, 0.3), 0.1, fc='black')
    ax.add_patch(end_outer)
    ax.add_patch(end_inner)
    
    # Flows
    draw_arrow(ax, 4.5, 5.85, 4.5, 5.5)
    draw_arrow(ax, 4.5, 4.8, 4.5, 4.5)
    draw_arrow(ax, 5.5, 4.0, 6.2, 4.0, "Invalid (Not CSV)")
    draw_arrow(ax, 4.5, 3.5, 4.5, 2.9, "Valid (.csv)")
    draw_arrow(ax, 4.5, 2.2, 4.5, 1.9)
    draw_arrow(ax, 3.6, 1.45, 2.5, 1.45, "No")
    draw_arrow(ax, 4.5, 1.0, 4.5, 0.48, "Yes")
    
    # Connect fallback to end
    ax.plot([1.5, 1.5, 4.5], [1.1, 0.3, 0.3], color='#475569', lw=1.5)
    draw_arrow(ax, 4.0, 0.3, 4.3, 0.3)
    
    # Connect warning to end
    ax.plot([7.2, 7.2, 4.5], [3.6, 0.3, 0.3], color='#475569', lw=1.5)
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "activity_diagram.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 8. SEQUENCE DIAGRAM ====================
def gen_sequence_diagram():
    fig, ax = get_clean_ax(figsize=(11, 7))
    ax.text(5.5, 6.6, "UML Sequence Diagram - Run Association Rule Mining", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Lifelines
    draw_box(ax, 0.5, 5.6, 1.5, 0.5, "Web Client\n(Browser UI)", fc='#1e293b')
    draw_box(ax, 3.2, 5.6, 1.8, 0.5, "Flask Router\n(app.py)", fc='#1e3a8a')
    draw_box(ax, 6.0, 5.6, 1.8, 0.5, "ML Engine\n(ml_model.py)", fc='#4f46e5')
    draw_box(ax, 8.8, 5.6, 1.8, 0.5, "SQLite DB\n(database.py)", fc='#0f766e')
    
    # Timeline lines
    ax.plot([1.25, 1.25], [0.5, 5.6], color='black', linestyle='--')
    ax.plot([4.1, 4.1], [0.5, 5.6], color='black', linestyle='--')
    ax.plot([6.9, 6.9], [0.5, 5.6], color='black', linestyle='--')
    ax.plot([9.7, 9.7], [0.5, 5.6], color='black', linestyle='--')
    
    # Activation boxes
    ax.add_patch(patches.Rectangle((1.2, 1.0), 0.1, 4.2, fc='#f1f5f9', ec='black'))
    ax.add_patch(patches.Rectangle((4.05, 1.3), 0.1, 3.7, fc='#f1f5f9', ec='black'))
    ax.add_patch(patches.Rectangle((6.85, 1.7), 0.1, 3.0, fc='#f1f5f9', ec='black'))
    ax.add_patch(patches.Rectangle((9.65, 2.1), 0.1, 1.5, fc='#f1f5f9', ec='black'))
    
    # Messages
    draw_arrow(ax, 1.3, 5.0, 4.05, 5.0, "GET /rules")
    draw_arrow(ax, 4.15, 4.6, 6.85, 4.6, "perform_apriori(support, conf)")
    draw_arrow(ax, 6.95, 4.1, 9.65, 4.1, "get_all_data()")
    
    # Database fetch
    draw_arrow(ax, 9.65, 3.1, 6.95, 3.1, "Return database rows", color='red')
    
    # Rule mining calculation
    draw_box(ax, 7.05, 2.6, 1.5, 0.4, "Run Apriori &\nBuild Rules", fc='#e2e8f0', ec='black', text_color='black', font_size=8)
    
    draw_arrow(ax, 6.85, 2.0, 4.15, 2.0, "Return rules list (dict)", color='red')
    draw_arrow(ax, 4.05, 1.4, 1.3, 1.4, "Render rules.html (table)", color='red')
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "sequence_diagram.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 9. ER DIAGRAM ====================
def gen_er_diagram():
    fig, ax = get_clean_ax(figsize=(10, 6))
    ax.text(5, 5.5, "Entity-Relationship (ER) Diagram", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Entity
    draw_box(ax, 3.5, 2.5, 3.0, 1.2, "ACCIDENT_DATA\n(Entity Table)", fc='#1e293b', ec='#3b82f6', bold=True)
    
    # Attributes
    attributes = [
        ("id (Primary Key)", 1.5, 3.9),
        ("date", 2.2, 4.8),
        ("location", 3.8, 5.0),
        ("weather", 5.8, 5.0),
        ("road_type", 7.6, 4.7),
        ("cause", 8.3, 3.4),
        ("vehicle_type", 8.0, 1.8),
        ("severity", 6.0, 1.0),
        ("id", 2.2, 1.8)
    ]
    for name, x, y in attributes:
        el = patches.Ellipse((x, y), 1.6, 0.6, fc='#f1f5f9', ec='#475569', lw=1.5)
        ax.add_patch(el)
        weight = 'bold' if 'Primary Key' in name else 'normal'
        ax.text(x, y, name, ha='center', va='center', fontsize=8, weight=weight, color='black')
        
        # Connect to entity
        ax.plot([x, 5.0], [y, 3.1], color='#64748b', lw=1)
        
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "er_diagram.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== 10. DATABASE SCHEMA ====================
def gen_db_schema():
    fig, ax = get_clean_ax(figsize=(10, 6))
    ax.text(5, 5.5, "Relational Database Schema (SQLite Table Layout)", ha='center', fontsize=14, weight='bold', color='#0f172a')
    
    # Table Header
    draw_box(ax, 2.5, 4.3, 5.0, 0.6, "Table: accident_data", fc='#0f766e', ec='#115e59', bold=True, font_size=11)
    
    # Columns
    cols = [
        ("id", "INTEGER PRIMARY KEY AUTOINCREMENT"),
        ("date", "TEXT (YYYY-MM-DD)"),
        ("location", "TEXT"),
        ("weather", "TEXT (Clear, Rain, Fog, Snow)"),
        ("road_type", "TEXT (Highway, Rural, Urban, Wet)"),
        ("cause", "TEXT (Speeding, Weather, etc.)"),
        ("vehicle_type", "TEXT (Car, SUV, Bike, Truck)"),
        ("severity", "TEXT (High, Low)")
    ]
    
    y = 3.85
    for cname, ctype in cols:
        draw_box(ax, 2.5, y, 2.0, 0.45, cname, fc='#f8fafc', ec='#cbd5e1', text_color='black', font_size=9)
        draw_box(ax, 4.5, y, 3.0, 0.45, ctype, fc='#f8fafc', ec='#cbd5e1', text_color='black', font_size=9)
        y -= 0.45
        
    # Indices section
    draw_box(ax, 2.5, 0.1, 5.0, 0.45, "Indexes:\n- idx_accident_severity ON accident_data(severity)\n- idx_accident_weather ON accident_data(weather)", fc='#e2e8f0', ec='#94a3b8', text_color='#1e293b', font_size=8)
    
    plt.tight_layout()
    plt.savefig(os.path.join(IMG_DIR, "database_schema.png"), dpi=200, bbox_inches='tight')
    plt.close()

# ==================== MOCKUPS / SCREENSHOTS GENERATION ====================

def make_dashboard_mockup(title, content_img_path, output_filename, active_link='dashboard'):
    w, h = 1200, 800
    img = Image.new('RGB', (w, h), color='#f1f5f9')
    draw = ImageDraw.Draw(img)
    
    # Browser Title bar (Toolbar)
    draw.rectangle([(0, 0), (w, 50)], fill='#cbd5e1')
    draw.ellipse([(15, 18), (27, 30)], fill='#ef4444')
    draw.ellipse([(35, 18), (47, 30)], fill='#f59e0b')
    draw.ellipse([(55, 18), (67, 30)], fill='#10b981')
    
    # Address Bar
    draw.rounded_rectangle([(100, 10), (w - 50, 40)], radius=5, fill='white', outline='#94a3b8')
    try:
        font_addr = ImageFont.truetype("arial.ttf", 14)
        font_logo = ImageFont.truetype("arial.ttf", 18)
        font_nav = ImageFont.truetype("arial.ttf", 14)
        font_title = ImageFont.truetype("arial.ttf", 22)
    except IOError:
        font_addr = ImageFont.load_default()
        font_logo = ImageFont.load_default()
        font_nav = ImageFont.load_default()
        font_title = ImageFont.load_default()
        
    draw.text((115, 17), "http://127.0.0.1:5000" + ("/" if active_link == 'dashboard' else f"/{active_link}"), fill='#64748b', font=font_addr)
    
    # Sidebar (left, dark mode)
    sidebar_w = 240
    draw.rectangle([(0, 50), (sidebar_w, h)], fill='#1e293b')
    
    # Logo / Title - Changed "AegisDrive AI" to "Road Accident Prediction"
    draw.text((15, 80), "Road Accident Prediction", fill='white', font=font_logo)
    draw.rectangle([(15, 110), (sidebar_w - 15, 111)], fill='#334155')
    
    # Navigation links
    links = [
        ('dashboard', 'Dashboard Home'),
        ('upload', 'Upload Dataset'),
        ('prediction', 'Risk Prediction'),
        ('visualization', 'Visualization Portal'),
        ('rules', 'Rule Mining Portal'),
        ('add_data', 'Add Accident Data')
    ]
    
    y = 140
    for key, label in links:
        if key == active_link:
            draw.rounded_rectangle([(15, y - 5), (sidebar_w - 15, y + 25)], radius=5, fill='#3b82f6')
            draw.text((30, y), label, fill='white', font=font_nav)
        else:
            draw.text((30, y), label, fill='#94a3b8', font=font_nav)
        y += 45
        
    # Main header
    draw.text((sidebar_w + 40, 80), title, fill='#0f172a', font=font_title)
    
    # Paste main content image if it exists
    if content_img_path and os.path.exists(content_img_path):
        content_img = Image.open(content_img_path)
        content_img = content_img.resize((880, 580), Image.Resampling.LANCZOS)
        img.paste(content_img, (sidebar_w + 40, 140))
        
    img.save(os.path.join(IMG_DIR, output_filename))

# Generate the mock content images using matplotlib and wrap them
def gen_mockup_images():
    # A. Dashboard Home Content
    fig, axs = plt.subplots(2, 2, figsize=(10, 6), dpi=150)
    fig.patch.set_facecolor('#f8fafc')
    
    # Top Left Widget 1: KPIs
    ax1 = axs[0, 0]
    ax1.axis('off')
    ax1.set_facecolor('#e2e8f0')
    ax1.text(0.1, 0.8, "TOTAL INCIDENTS", fontsize=10, color='#64748b', weight='bold')
    ax1.text(0.1, 0.4, "4,512", fontsize=28, color='#0f172a', weight='bold')
    ax1.text(0.1, 0.2, "+12% compared to last quarter", fontsize=8, color='#10b981')
    rect = patches.Rectangle((0, 0), 1, 1, fill=False, ec='#cbd5e1', transform=ax1.transAxes, lw=1.5)
    ax1.add_patch(rect)
    
    # Top Right Widget 2: Risk Profile
    ax2 = axs[0, 1]
    ax2.axis('off')
    ax2.text(0.1, 0.8, "ACCIDENT SEVERITY RATIO", fontsize=10, color='#64748b', weight='bold')
    ax2.text(0.1, 0.4, "HIGH RISK: 32.4%", fontsize=18, color='#ef4444', weight='bold')
    ax2.text(0.1, 0.2, "LOW RISK: 67.6%", fontsize=18, color='#22c55e', weight='bold')
    rect = patches.Rectangle((0, 0), 1, 1, fill=False, ec='#cbd5e1', transform=ax2.transAxes, lw=1.5)
    ax2.add_patch(rect)
    
    # Bottom Left Widget 3: Mini Bar Chart
    ax3 = axs[1, 0]
    causes = ['Speed', 'Distract', 'Weather', 'Drunk', 'Mech']
    counts = [150, 120, 80, 60, 30]
    ax3.bar(causes, counts, color='#3b82f6')
    ax3.set_title("Accident Causes", fontsize=9, weight='bold')
    ax3.tick_params(labelsize=8)
    
    # Bottom Right Widget 4: Mini Pie Chart
    ax4 = axs[1, 1]
    weather = ['Clear', 'Rain', 'Fog', 'Snow']
    shares = [300, 150, 50, 20]
    ax4.pie(shares, labels=weather, colors=['#3b82f6', '#10b981', '#f59e0b', '#ef4444'], autopct='%1.1f%%', textprops={'fontsize': 7})
    ax4.set_title("Weather Distribution", fontsize=9, weight='bold')
    
    plt.tight_layout()
    temp_path = os.path.join(BASE_DIR, "temp_dash_home.png")
    plt.savefig(temp_path, bbox_inches='tight')
    plt.close()
    
    make_dashboard_mockup("Dashboard Safety Overview", temp_path, "dashboard_home.png", 'dashboard')
    
    # B. Upload Dataset Page
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    rect_drop = patches.FancyBboxPatch((1, 2), 8, 3, boxstyle="round,pad=0.2", fc='white', ec='#3b82f6', linestyle='--', lw=2)
    ax.add_patch(rect_drop)
    ax.text(5, 3.8, "Drag and Drop Accident CSV Telemetry File Here", ha='center', fontsize=12, color='#1e293b', weight='bold')
    ax.text(5, 3.2, "or click to select file from local directories", ha='center', fontsize=9, color='#64748b')
    
    rect_file = patches.FancyBboxPatch((2, 0.5), 6, 1, boxstyle="round,pad=0.1", fc='#e2e8f0', ec='#cbd5e1', lw=1)
    ax.add_patch(rect_file)
    ax.text(2.3, 1.1, "Selected File: road_safety_historic_2025.csv (2.4 MB)", fontsize=9, color='#0f172a', weight='bold')
    ax.text(2.3, 0.7, "Ready for model retraining pipeline", fontsize=8, color='#64748b')
    
    rect_btn = patches.FancyBboxPatch((6.3, 0.7), 1.5, 0.6, boxstyle="round,pad=0.05", fc='#10b981', ec='#059669')
    ax.add_patch(rect_btn)
    ax.text(7.05, 1.0, "Train Model", ha='center', va='center', color='white', fontsize=10, weight='bold')
    
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    temp_path_upload = os.path.join(BASE_DIR, "temp_upload.png")
    plt.savefig(temp_path_upload, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Upload Dataset & ML Control Cockpit", temp_path_upload, "upload_dataset.png", 'upload')
    
    # C. Prediction Page Form
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    
    ax.text(0.5, 5.2, "Enter Accident Telemetry Scenario Parameters:", fontsize=12, weight='bold', color='#1e293b')
    
    fields = [
        ("Weather Condition:", "Rainy (1.0)"),
        ("Road Surface Type:", "Wet Highway (2.0)"),
        ("Time of Day:", "Nighttime (0.0)"),
        ("Vehicle Category:", "Sport Utility Vehicle - SUV (1.0)"),
        ("Traffic Density:", "High congestion (3.0)")
    ]
    
    y = 4.2
    for label, default in fields:
        ax.text(0.5, y + 0.1, label, fontsize=10, color='#475569', weight='bold')
        rect_input = patches.FancyBboxPatch((4.0, y - 0.1), 5.0, 0.4, boxstyle="round,pad=0.05", fc='white', ec='#cbd5e1')
        ax.add_patch(rect_input)
        ax.text(4.2, y + 0.1, default, fontsize=9, color='#0f172a')
        y -= 0.7
        
    rect_pbtn = patches.FancyBboxPatch((4.0, y), 2.0, 0.5, boxstyle="round,pad=0.05", fc='#3b82f6', ec='#2563eb')
    ax.add_patch(rect_pbtn)
    ax.text(5.0, y + 0.25, "Execute Risk Inference", ha='center', va='center', color='white', fontsize=10, weight='bold')
    
    temp_path_pred = os.path.join(BASE_DIR, "temp_pred.png")
    plt.savefig(temp_path_pred, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Real-Time Accident Risk Prediction", temp_path_pred, "risk_prediction.png", 'prediction')
    
    # D. Prediction Results Output (HIGH RISK case)
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    
    ax.text(0.5, 5.2, "Prediction Results Output:", fontsize=12, weight='bold', color='#1e293b')
    
    rect_alert = patches.FancyBboxPatch((1.0, 2.0), 8.0, 2.5, boxstyle="round,pad=0.2", fc='#fee2e2', ec='#f87171', lw=2)
    ax.add_patch(rect_alert)
    ax.text(5.0, 3.8, "HIGH SEVERITY ACCIDENT RISK DETECTED", ha='center', fontsize=14, color='#991b1b', weight='bold')
    ax.text(5.0, 3.2, "Random Forest Classifier Inference: High Hazard Profile", ha='center', fontsize=11, color='#b91c1c')
    ax.text(5.0, 2.6, "Inference Probability Score: 87.2%", ha='center', fontsize=11, color='#b91c1c', weight='bold')
    
    temp_path_res = os.path.join(BASE_DIR, "temp_pred_results.png")
    plt.savefig(temp_path_res, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Real-Time Accident Risk Prediction - Results", temp_path_res, "prediction_results.png", 'prediction')
    
    # E. Visualization Portal
    fig, axs = plt.subplots(2, 2, figsize=(10, 6), dpi=150)
    fig.patch.set_facecolor('#f8fafc')
    
    ax1 = axs[0, 0]
    causes = ['Speeding', 'Drunk Driving', 'Distraction', 'Weather', 'Mechanical']
    counts = [150, 120, 80, 60, 30]
    ax1.barh(causes, counts, color='#3b82f6')
    ax1.set_title("Accident Cause Distribution", fontsize=10, weight='bold')
    ax1.tick_params(labelsize=8)
    
    ax2 = axs[0, 1]
    labels = ['Clear', 'Rain', 'Fog', 'Snow']
    sizes = [300, 150, 50, 20]
    ax2.pie(sizes, labels=labels, autopct='%1.1f%%', colors=['#60a5fa', '#34d399', '#fbbf24', '#f87171'], textprops={'fontsize': 8})
    ax2.set_title("Weather Conditions Proportion", fontsize=10, weight='bold')
    
    ax3 = axs[1, 0]
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    accidents = [120, 150, 140, 180, 170, 210]
    ax3.plot(months, accidents, color='#4f46e5', marker='o', lw=2)
    ax3.fill_between(months, accidents, color='#c7d2fe', alpha=0.5)
    ax3.set_title("Simulated Monthly Trend", fontsize=10, weight='bold')
    ax3.tick_params(labelsize=8)
    
    ax4 = axs[1, 1]
    sev_labels = ['High Severity', 'Low Severity']
    sev_sizes = [125, 340]
    ax4.pie(sev_sizes, labels=sev_labels, autopct='%1.1f%%', colors=['#f87171', '#34d399'], wedgeprops=dict(width=0.4), textprops={'fontsize': 8})
    ax4.set_title("Risk Severity Comparison", fontsize=10, weight='bold')
    
    plt.tight_layout()
    temp_path_vis = os.path.join(BASE_DIR, "temp_vis.png")
    plt.savefig(temp_path_vis, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Analytical Safety Visualizations", temp_path_vis, "visualization.png", 'visualization')
    make_dashboard_mockup("Analytical Safety Visualizations", temp_path_vis, "charts.png", 'visualization')
    
    # F. Rule Mining Portal & Results
    fig, ax = get_clean_ax(figsize=(10, 6))
    ax.text(5, 5.6, "Apriori Association Rule Mining - Mined Rules", ha='center', fontsize=12, weight='bold', color='#1e293b')
    
    headers = ["Association Rule (X \u2192 Y)", "Support", "Confidence", "Lift"]
    x_pos = [0.5, 6.0, 7.5, 9.0]
    for h_title, x in zip(headers, x_pos):
        ax.text(x, 5.0, h_title, fontsize=10, weight='bold', color='#475569')
        
    ax.plot([0.2, 9.8], [4.8, 4.8], color='#cbd5e1', lw=1.5)
    
    rules = [
        ("[Rain + Wet Road] \u2192 [High Severity]", "0.182", "0.850", "2.100"),
        ("[Nighttime + Fog] \u2192 [High Severity]", "0.115", "0.780", "1.920"),
        ("[Speeding + Wet Road] \u2192 [High Severity]", "0.145", "0.760", "1.870"),
        ("[Drunk Driving] \u2192 [High Severity]", "0.220", "0.740", "1.820"),
        ("[Clear + Dry Road] \u2192 [Low Severity]", "0.340", "0.890", "1.310"),
        ("[Daylight + Urban] \u2192 [Low Severity]", "0.280", "0.860", "1.260"),
    ]
    
    y = 4.3
    for rule_txt, sup, conf, lift in rules:
        ax.text(0.5, y, rule_txt, fontsize=9, color='#0f172a')
        ax.text(6.0, y, sup, fontsize=9, color='#0f172a')
        ax.text(7.5, y, conf, fontsize=9, color='#0f172a')
        ax.text(9.0, y, lift, fontsize=9, color='#0f172a')
        ax.plot([0.2, 9.8], [y - 0.15, y - 0.15], color='#f1f5f9', lw=1)
        y -= 0.6
        
    temp_path_rules = os.path.join(BASE_DIR, "temp_rules.png")
    plt.savefig(temp_path_rules, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Apriori Association Rule Mining", temp_path_rules, "rule_mining.png", 'rules')
    make_dashboard_mockup("Apriori Association Rule Mining", temp_path_rules, "rule_mining_results.png", 'rules')
    
    # G. Add Accident Data Module
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.axis('off')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    
    ax.text(0.5, 5.2, "Manual Incident Registration Form:", fontsize=12, weight='bold', color='#1e293b')
    
    fields_add = [
        ("Incident Date:", "2026-06-13"),
        ("Incident Location:", "National Highway 66 (NH-66), Neyyattinkara"),
        ("Weather Condition:", "Rainy"),
        ("Road Surface Type:", "Wet Highway"),
        ("Primary Accident Cause:", "Speeding"),
        ("Vehicle Class Type:", "SUV"),
        ("Severity Outcome:", "High Severity")
    ]
    
    y = 4.2
    for label, val in fields_add:
        ax.text(0.5, y + 0.05, label, fontsize=9, color='#475569', weight='bold')
        rect_input = patches.FancyBboxPatch((3.5, y - 0.1), 5.5, 0.35, boxstyle="round,pad=0.03", fc='white', ec='#cbd5e1')
        ax.add_patch(rect_input)
        ax.text(3.7, y + 0.05, val, fontsize=8.5, color='#0f172a')
        y -= 0.55
        
    rect_sbtn = patches.FancyBboxPatch((3.5, y), 2.2, 0.45, boxstyle="round,pad=0.03", fc='#10b981', ec='#059669')
    ax.add_patch(rect_sbtn)
    ax.text(4.6, y + 0.2, "Add Record to DB", ha='center', va='center', color='white', fontsize=9.5, weight='bold')
    
    temp_path_add = os.path.join(BASE_DIR, "temp_add_data.png")
    plt.savefig(temp_path_add, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("Manual Incident Telemetry Registration", temp_path_add, "add_accident_data.png", 'add_data')
    
    # H. Reports Section
    fig, ax = get_clean_ax(figsize=(10, 6))
    ax.text(0.5, 5.3, "Generate Accident Safety Reports", fontsize=12, weight='bold', color='#1e293b')
    
    draw_box(ax, 0.5, 4.3, 2.0, 0.7, "Report Type:\nHistorical Analysis", fc='#f8fafc', ec='#cbd5e1', text_color='black', font_size=9)
    draw_box(ax, 2.8, 4.3, 2.0, 0.7, "Date Range:\n01/01/2026 - 13/06/2026", fc='#f8fafc', ec='#cbd5e1', text_color='black', font_size=9)
    draw_box(ax, 5.1, 4.3, 2.0, 0.7, "Format:\nPDF / CSV / Word", fc='#f8fafc', ec='#cbd5e1', text_color='black', font_size=9)
    
    draw_box(ax, 7.4, 4.3, 2.0, 0.7, "Export Report", fc='#3b82f6', ec='#2563eb', font_size=10, bold=True)
    
    ax.text(0.5, 3.4, "Recent Generated Reports:", fontsize=10, weight='bold', color='#1e293b')
    headers_rep = ["Report Title", "Date Created", "Status", "Size"]
    x_rep = [0.5, 4.5, 7.0, 8.5]
    for ht, x in zip(headers_rep, x_rep):
        ax.text(x, 2.9, ht, fontsize=9, weight='bold', color='#475569')
    ax.plot([0.2, 9.8], [2.75, 2.75], color='#cbd5e1', lw=1.5)
    
    reps = [
        ("Weekly Traffic Incident Summary Q2.pdf", "2026-06-12", "Completed", "1.2 MB"),
        ("Monthly Accident Risk Prediction Audit.xlsx", "2026-06-01", "Completed", "840 KB"),
        ("NH-66 Hotspot Cluster Mapping Analysis.pdf", "2026-05-18", "Completed", "3.4 MB"),
        ("Apriori Association Safety Rules Matrix.csv", "2026-05-02", "Completed", "110 KB"),
    ]
    
    y = 2.3
    for title, dt, status, size in reps:
        ax.text(0.5, y, title, fontsize=8.5, color='#0f172a')
        ax.text(4.5, y, dt, fontsize=8.5, color='#0f172a')
        ax.text(7.0, y, status, fontsize=8.5, color='#10b981', weight='bold')
        ax.text(8.5, y, size, fontsize=8.5, color='#0f172a')
        ax.plot([0.2, 9.8], [y - 0.15, y - 0.15], color='#f1f5f9', lw=1)
        y -= 0.5
        
    temp_path_rep = os.path.join(BASE_DIR, "temp_reports.png")
    plt.savefig(temp_path_rep, bbox_inches='tight')
    plt.close()
    make_dashboard_mockup("System Safety Reports Generation", temp_path_rep, "reports_section.png", 'dashboard')

    temp_files = [
        "temp_dash_home.png", "temp_upload.png", "temp_pred.png", 
        "temp_pred_results.png", "temp_vis.png", "temp_rules.png", 
        "temp_add_data.png", "temp_reports.png"
    ]
    for tf in temp_files:
        p = os.path.join(BASE_DIR, tf)
        if os.path.exists(p):
            os.remove(p)

if __name__ == '__main__':
    print("Generating diagrams...")
    gen_sys_arch()
    gen_sys_workflow()
    gen_dfd_level_0()
    gen_dfd_level_1()
    gen_dfd_level_2()
    gen_use_case()
    gen_activity_diagram()
    gen_sequence_diagram()
    gen_er_diagram()
    gen_db_schema()
    
    print("Generating dashboard mockups...")
    gen_mockup_images()
    print("All visuals generated successfully!")
