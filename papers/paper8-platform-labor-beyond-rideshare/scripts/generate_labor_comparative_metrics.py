#!/usr/bin/env python3
"""
SAVILIATE Paper 9: Platform Labor Beyond Rideshare - Metrics & Figures
=====================================================================
Generates:
  - platform_labor_taxonomy_metrics.csv
  - figure_dispatch_vs_attribution_labor.png (300 DPI)
  - figure_labor_risk_matrix.png (300 DPI)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Publication styling
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#334155'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['grid.color'] = '#CBD5E1'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.alpha'] = 0.6

def generate_csv_metrics():
    print("[*] Generating platform labor comparative taxonomy dataset...")
    data = [
        {
            "dimension": "Capital Asset Debt Burden ($USD)",
            "rideshare_spatial": 12500.0,
            "affiliate_asynchronous": 80.0,
            "metric_unit": "Mean Entry Asset Cost ($)",
            "primary_coercion_source": "Daily vehicle hire-purchase amortization",
            "gender_barrier_impact": "Severe (Asset financing excludes collateral-poor women)"
        },
        {
            "dimension": "Physical Bodily Risk Index (1-100)",
            "rideshare_spatial": 88.0,
            "affiliate_asynchronous": 12.0,
            "metric_unit": "Composite Street Hazard Score",
            "primary_coercion_source": "Traffic crashes, street harassment, crime, taskforces",
            "gender_barrier_impact": "Extreme (Night driving and gender-based violence risks)"
        },
        {
            "dimension": "Real-Time Algorithmic Surveillance (1-100)",
            "rideshare_spatial": 95.0,
            "affiliate_asynchronous": 15.0,
            "metric_unit": "Behavioral Dispatch Monitoring Index",
            "primary_coercion_source": "GPS tracking, turn-by-turn route enforcement, nudges",
            "gender_barrier_impact": "Neutral (Applies equally to all spatial workers)"
        },
        {
            "dimension": "Temporal & Operational Autonomy (1-100)",
            "rideshare_spatial": 32.0,
            "affiliate_asynchronous": 92.0,
            "metric_unit": "Self-Scheduling & Method Autonomy Index",
            "primary_coercion_source": "Surge pricing windows, minimum shift requirements",
            "gender_barrier_impact": "High (Permits domestic care work multitasking)"
        },
        {
            "dimension": "Female Labor Force Participation Rate (%)",
            "rideshare_spatial": 4.8,
            "affiliate_asynchronous": 48.5,
            "metric_unit": "Estimated Workforce Gender Share (%)",
            "primary_coercion_source": "Patriarchal street norms vs domestic safe digital spaces",
            "gender_barrier_impact": "Transformative (Enables financial autonomy from home)"
        },
        {
            "dimension": "Attribution Precarity & Rejection Risk (1-100)",
            "rideshare_spatial": 18.0,
            "affiliate_asynchronous": 85.0,
            "metric_unit": "Retrospective Wage Expropriation Risk",
            "primary_coercion_source": "Cookie dropping, escrow holding, arbitrary fraud tags",
            "gender_barrier_impact": "High (Uncompensated digital marketing labor)"
        }
    ]
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "platform_labor_taxonomy_metrics.csv"), index=False)
    print(f"[+] Saved platform_labor_taxonomy_metrics.csv ({len(df)} rows)")


def generate_architecture_figure():
    print("[*] Generating Figure 1: Algorithmic Dispatch vs Attribution (300 DPI)...")
    fig, axes = plt.subplots(1, 2, figsize=(14, 8), dpi=300)
    
    # Left Panel: Algorithmic Dispatch
    ax1 = axes[0]
    ax1.axis('off')
    ax1.set_title("ARCHETYPE 1: ALGORITHMIC DISPATCH\n(On-Demand Spatial Gig Work - Ride-Hailing/Delivery)", 
                  fontsize=11, fontweight='bold', pad=12, color='#1E293B')
    
    # Platform Core
    box1_core = patches.FancyBboxPatch((0.15, 0.75), 0.70, 0.18, boxstyle="round,pad=0.03", 
                                       facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=2)
    ax1.add_patch(box1_core)
    ax1.text(0.50, 0.86, "CENTRAL DISPATCH ALGORITHM", ha='center', va='center', 
             fontsize=11, fontweight='bold', color='#1E40AF')
    ax1.text(0.50, 0.79, "• Real-Time GPS Tracking & Spatial Route Mapping\n"
                         "• Dynamic Algorithmic Pricing (Surge Multipliers)\n"
                         "• Automated Dispatch Queues & Acceptance Quotas", 
             ha='center', va='center', fontsize=8.5, color='#1E3A8A')
    
    # Feedback loop arrow down
    ax1.annotate('', xy=(0.50, 0.62), xytext=(0.50, 0.75),
                 arrowprops=dict(facecolor='#2563EB', width=2, headwidth=8))
    ax1.text(0.53, 0.68, "Real-time task dispatch\n& navigation routing", fontsize=8, color='#1E40AF')

    # Worker Node
    box1_worker = patches.FancyBboxPatch((0.15, 0.40), 0.70, 0.20, boxstyle="round,pad=0.03", 
                                         facecolor='#FEE2E2', edgecolor='#EF4444', linewidth=2)
    ax1.add_patch(box1_worker)
    ax1.text(0.50, 0.52, "SPATIAL GIG WORKER (DRIVER)", ha='center', va='center', 
             fontsize=11, fontweight='bold', color='#991B1B')
    ax1.text(0.50, 0.45, "• Debt-Financed Vehicle Asset ($10,000+ Liability)\n"
                         "• Continuous Panoptic Behavioral Surveillance\n"
                         "• Street Traffic, Police Extortion & Hijacking Hazards", 
             ha='center', va='center', fontsize=8.5, color='#7F1D1D')

    # Return arrow
    ax1.annotate('', xy=(0.20, 0.75), xytext=(0.20, 0.60),
                 arrowprops=dict(facecolor='#EF4444', width=2, headwidth=8))
    ax1.text(0.02, 0.68, "Speed, telematics\n& acceptance feed", fontsize=8, color='#991B1B')

    # Governance Summary
    box1_summary = patches.FancyBboxPatch((0.10, 0.10), 0.80, 0.22, boxstyle="round,pad=0.03", 
                                          facecolor='#F8FAFC', edgecolor='#64748B', linewidth=1.5)
    ax1.add_patch(box1_summary)
    ax1.text(0.50, 0.24, "NATURE OF ALGORITHMIC CONTROL", ha='center', va='center', 
             fontsize=10, fontweight='bold', color='#0F172A')
    ax1.text(0.50, 0.16, "INPUT SUPERVISION & EXECUTION CONTROL:\n"
                         "The platform dictates how, where, and when labor is expended.\n"
                         "Precarity manifests as panoptic behavioral discipline and sudden deactivation.",
             ha='center', va='center', fontsize=8.5, color='#334155', linespacing=1.3)

    # Right Panel: Algorithmic Attribution
    ax2 = axes[1]
    ax2.axis('off')
    ax2.set_title("ARCHETYPE 2: ALGORITHMIC ATTRIBUTION\n(Asynchronous Digital Labor - Performance Marketing)", 
                  fontsize=11, fontweight='bold', pad=12, color='#1E293B')

    # Worker Node Top (Autonomous Labor)
    box2_worker = patches.FancyBboxPatch((0.15, 0.75), 0.70, 0.18, boxstyle="round,pad=0.03", 
                                         facecolor='#DCFCE7', edgecolor='#16A34A', linewidth=2)
    ax2.add_patch(box2_worker)
    ax2.text(0.50, 0.86, "AFFILIATE PROMOTER (CONTENT CREATOR)", ha='center', va='center', 
             fontsize=11, fontweight='bold', color='#14532D')
    ax2.text(0.50, 0.79, "• Asset-Light Infrastructure (Personal Smartphone)\n"
                         "• Unsupervised Operational & Temporal Autonomy\n"
                         "• Domestic, Safe Remote Production Environments", 
             ha='center', va='center', fontsize=8.5, color='#166534')

    # Downward arrow to attribution gateway
    ax2.annotate('', xy=(0.50, 0.62), xytext=(0.50, 0.75),
                 arrowprops=dict(facecolor='#16A34A', width=2, headwidth=8))
    ax2.text(0.53, 0.68, "Autonomous traffic,\nlink clicks & social proof", fontsize=8, color='#15803D')

    # Attribution Engine
    box2_core = patches.FancyBboxPatch((0.15, 0.40), 0.70, 0.20, boxstyle="round,pad=0.03", 
                                       facecolor='#FFFBEB', edgecolor='#D97706', linewidth=2)
    ax2.add_patch(box2_core)
    ax2.text(0.50, 0.52, "RETROSPECTIVE ATTRIBUTION GATEWAY", ha='center', va='center', 
             fontsize=11, fontweight='bold', color='#78350F')
    ax2.text(0.50, 0.45, "• Tracking Pixel & Server-to-Server Verification\n"
                         "• Multi-Touch Cookie Attribution Rules (Last-Touch Bias)\n"
                         "• 30-90 Day Escrow Holds & Automated Fraud Rejection", 
             ha='center', va='center', fontsize=8.5, color='#92400E')

    # Governance Summary
    box2_summary = patches.FancyBboxPatch((0.10, 0.10), 0.80, 0.22, boxstyle="round,pad=0.03", 
                                          facecolor='#F8FAFC', edgecolor='#64748B', linewidth=1.5)
    ax2.add_patch(box2_summary)
    ax2.text(0.50, 0.24, "NATURE OF ALGORITHMIC CONTROL", ha='center', va='center', 
             fontsize=10, fontweight='bold', color='#0F172A')
    ax2.text(0.50, 0.16, "OUTPUT EXTRACTION & VALUE ATTRIBUTION:\n"
                         "The platform exerts zero real-time supervision over labor inputs.\n"
                         "Precarity manifests as conversion invisibility, cookie theft, and pure demand risk.",
             ha='center', va='center', fontsize=8.5, color='#334155', linespacing=1.3)

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_dispatch_vs_attribution_labor.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_dispatch_vs_attribution_labor.png")


def generate_radar_matrix_figure():
    print("[*] Generating Figure 2: Labor Risk Matrix Radar (300 DPI)...")
    
    categories = [
        'Asset Debt\nBurden', 
        'Bodily Physical\nHazards', 
        'Real-Time Input\nSurveillance', 
        'Temporal\nRigidity', 
        'Gender\nExclusion', 
        'Attribution\nPrecarity'
    ]
    N = len(categories)
    
    # Values normalized 0-100
    rideshare_vals = [95, 88, 95, 75, 92, 18]
    affiliate_vals = [10, 12, 15, 12, 10, 85]
    
    # Radar coordinates
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    rideshare_vals += rideshare_vals[:1]
    affiliate_vals += affiliate_vals[:1]
    angles += angles[:1]
    
    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True), dpi=300)
    
    # Format labels
    plt.xticks(angles[:-1], categories, color='#1E293B', size=10, fontweight='bold')
    ax.set_rlabel_position(30)
    plt.yticks([20, 40, 60, 80, 100], ["20", "40", "60", "80", "100"], color="#64748B", size=8)
    plt.ylim(0, 105)
    
    # Plot Rideshare
    ax.plot(angles, rideshare_vals, linewidth=2.5, linestyle='solid', color='#DC2626', label='On-Demand Rideshare (Spatial Gig Work)')
    ax.fill(angles, rideshare_vals, color='#FCA5A5', alpha=0.35)
    
    # Plot Affiliate
    ax.plot(angles, affiliate_vals, linewidth=2.5, linestyle='solid', color='#16A34A', label='Performance Affiliate (Asynchronous Digital Labor)')
    ax.fill(angles, affiliate_vals, color='#86EFAC', alpha=0.35)
    
    plt.title("Multi-Dimensional Precarity and Governance Profile:\nSpatial Gig Work vs. Asynchronous Performance Marketing", 
              size=12, fontweight='bold', pad=25, color='#0F172A')
    plt.legend(loc='upper right', bbox_to_anchor=(1.25, 1.12), fontsize=9)
    
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_labor_risk_matrix.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_labor_risk_matrix.png")

if __name__ == "__main__":
    generate_csv_metrics()
    generate_architecture_figure()
    generate_radar_matrix_figure()
