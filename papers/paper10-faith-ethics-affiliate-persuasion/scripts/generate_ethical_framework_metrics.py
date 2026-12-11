#!/usr/bin/env python3
"""
SAVILIATE Paper 10: Faith Ethics, Digital Simony & Commissioned Persuasion
========================================================================
Generates:
  - ecclesiastical_funding_ethics_taxonomy.csv
  - figure_ecclesiastical_funding_spectrum.png (300 DPI)
  - figure_ministry_ethical_matrix.png (300 DPI)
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
    print("[*] Generating ecclesiastical funding ethics taxonomy dataset...")
    data = [
        {
            "funding_model": "Sacred Free-Will Offerings & Tithes",
            "theological_grounding": "Deut 14, 1 Cor 9:14, 2 Cor 9:7",
            "fiduciary_integrity_score": 98.0,
            "prophetic_independence_score": 95.0,
            "commercial_surveillance_level": "None (Private pastoral covenant)",
            "conflict_of_interest_risk": "Low (Direct congregational covenant)",
            "ecclesiastical_classification": "Normative Sacred Stewardship"
        },
        {
            "funding_model": "Publishing & Resource Distribution",
            "theological_grounding": "Gal 6:6, 1 Tim 5:17-18",
            "fiduciary_integrity_score": 85.0,
            "prophetic_independence_score": 82.0,
            "commercial_surveillance_level": "Minimal (Standard retail transaction)",
            "conflict_of_interest_risk": "Low to Moderate (Content royalties)",
            "ecclesiastical_classification": "Legitimate Institutional Commerce"
        },
        {
            "funding_model": "Fixed Institutional Grants & Sponsorships",
            "theological_grounding": "Phil 4:14-16, Luke 8:1-3",
            "fiduciary_integrity_score": 75.0,
            "prophetic_independence_score": 68.0,
            "commercial_surveillance_level": "Moderate (Disclosed public underwriting)",
            "conflict_of_interest_risk": "Moderate (Donor influence on institutional agenda)",
            "ecclesiastical_classification": "Permissible Public Patronage"
        },
        {
            "funding_model": "Transparent Institutional Affiliate Links",
            "theological_grounding": "2 Cor 4:2, 2 Cor 8:21 (With Strict Governance)",
            "fiduciary_integrity_score": 58.0,
            "prophetic_independence_score": 52.0,
            "commercial_surveillance_level": "High (Third-party tracking cookies)",
            "conflict_of_interest_risk": "Substantial (Conversion incentive per click)",
            "ecclesiastical_classification": "Conditioned Boundary Model"
        },
        {
            "funding_model": "Undisclosed Performance Affiliate Promotion",
            "theological_grounding": "Condemned: Acts 8:18-24, 2 Cor 2:17, Exod 23:8",
            "fiduciary_integrity_score": 15.0,
            "prophetic_independence_score": 10.0,
            "commercial_surveillance_level": "Aggressive (Opaque ad-tech pixel funnels)",
            "conflict_of_interest_risk": "Severe (Hidden commercial agency)",
            "ecclesiastical_classification": "Digital Simony & Trust Commodification"
        }
    ]
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "ecclesiastical_funding_ethics_taxonomy.csv"), index=False)
    print(f"[+] Saved ecclesiastical_funding_ethics_taxonomy.csv ({len(df)} rows)")


def generate_spectrum_figure():
    print("[*] Generating Figure 1: Ecclesiastical Funding Spectrum (300 DPI)...")
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    ax.axis('off')
    
    # Title
    ax.text(0.50, 0.93, "THE SPECTRUM OF ECCLESIASTICAL REVENUE MECHANISMS", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#0F172A')
    ax.text(0.50, 0.87, "From Sacred Voluntary Stewardship to Algorithmic Digital Simony", 
            ha='center', va='center', fontsize=9.5, color='#475569')

    # Spectrum Bar
    gradient_box = patches.FancyBboxPatch((0.05, 0.50), 0.90, 0.22, boxstyle="round,pad=0.02",
                                          facecolor='#F1F5F9', edgecolor='#94A3B8', linewidth=1.5)
    ax.add_patch(gradient_box)
    
    # 5 Zones
    zones = [
        {"x": 0.06, "w": 0.17, "col": "#DCFCE7", "bcol": "#16A34A", "title": "ZONE 1\nSACRED STEWARDSHIP", 
         "desc": "• Free-will tithes\n• Sacrificial offerings\n• Pure koinonia"},
        {"x": 0.24, "w": 0.17, "col": "#E0F2FE", "bcol": "#0284C7", "title": "ZONE 2\nRESOURCE PUBLISHING", 
         "desc": "• Books & curriculum\n• Transparent cost\n• Disinterested pricing"},
        {"x": 0.42, "w": 0.17, "col": "#FEF3C7", "bcol": "#D97706", "title": "ZONE 3\nPUBLIC PATRONAGE", 
         "desc": "• Disclosed grants\n• Fixed event underwriting\n• Institutional review"},
        {"x": 0.60, "w": 0.17, "col": "#FFEDD5", "bcol": "#EA580C", "title": "ZONE 4\nMONITORED AFFILIATE", 
         "desc": "• Strict disclosure\n• Board escrow control\n• Zero pulpit promotion"},
        {"x": 0.78, "w": 0.16, "col": "#FEE2E2", "bcol": "#DC2626", "title": "ZONE 5\nDIGITAL SIMONY", 
         "desc": "• Undisclosed links\n• Tracking funnels\n• Spiritual extortion"}
    ]
    
    for z in zones:
        p = patches.FancyBboxPatch((z["x"], 0.52), z["w"], 0.18, boxstyle="round,pad=0.015",
                                   facecolor=z["col"], edgecolor=z["bcol"], linewidth=1.5)
        ax.add_patch(p)
        ax.text(z["x"] + z["w"]/2, 0.64, z["title"], ha='center', va='center', fontsize=8.5, fontweight='bold', color=z["bcol"])
        ax.text(z["x"] + z["w"]/2, 0.56, z["desc"], ha='center', va='center', fontsize=7.5, color='#1E293B')

    # Spectrum Arrow
    ax.annotate('', xy=(0.95, 0.44), xytext=(0.05, 0.44),
                arrowprops=dict(facecolor='#DC2626', width=2.5, headwidth=10))
    ax.text(0.05, 0.40, "Maximum Fiduciary Integrity\n& Spiritual Trust", ha='left', va='top', fontsize=8.5, fontweight='bold', color='#16A34A')
    ax.text(0.95, 0.40, "Maximum Commercial Extraction\n& Digital Simony Risk", ha='right', va='top', fontsize=8.5, fontweight='bold', color='#DC2626')

    # The Red Line of Pastoral Compromise
    ax.plot([0.77, 0.77], [0.15, 0.78], color='#DC2626', linestyle='--', linewidth=2)
    ax.text(0.77, 0.12, "THE ETHICAL RED LINE\n(Violation of Acts 8:18-24 & 1 Cor 9)", 
            ha='center', va='center', fontsize=8.5, fontweight='bold', color='#991B1B')

    # Institutional Safeguards Box
    box_safe = patches.FancyBboxPatch((0.08, 0.10), 0.62, 0.22, boxstyle="round,pad=0.02",
                                      facecolor='#F8FAFC', edgecolor='#334155', linewidth=1.2)
    ax.add_patch(box_safe)
    ax.text(0.39, 0.26, "MANDATORY MINISTERIAL INTEGRITY CONDITIONS", ha='center', va='center', fontsize=9.5, fontweight='bold', color='#0F172A')
    ax.text(0.39, 0.17, "1. Liturgical Quarantine: Zero commercial promotion during worship or preaching.\n"
                         "2. Absolute Non-Inurement: 100% of commissions flow to ministry general funds; $0 to pastors.\n"
                         "3. Prominent Disclosure: Mandatory plain-language tagging before user clicks.",
            ha='center', va='center', fontsize=8, color='#334155', linespacing=1.3)

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_ecclesiastical_funding_spectrum.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_ecclesiastical_funding_spectrum.png")


def generate_matrix_figure():
    print("[*] Generating Figure 2: Ministry Ethical Decision Matrix (300 DPI)...")
    fig, ax = plt.subplots(figsize=(9, 8), dpi=300)
    
    # 4 Quadrants
    ax.axhline(50, color='#64748B', linestyle='--', linewidth=1.5)
    ax.axvline(50, color='#64748B', linestyle='--', linewidth=1.5)
    
    # Quadrant 1: High Alignment, Low Conflict (Top-Left)
    ax.fill_between([0, 50], [50, 50], [100, 100], color='#DCFCE7', alpha=0.5)
    ax.text(25, 80, "QUADRANT I:\nNORMATIVE MINISTRY\nSTEWARDSHIP", ha='center', va='center', fontsize=10, fontweight='bold', color='#166534')
    ax.text(25, 65, "• Scriptural curriculum\n• Educational resource publishing\n• Transparent ministry subsidies\n(Permissible with standard audit)", 
            ha='center', va='center', fontsize=8, color='#14532D')

    # Quadrant 2: High Alignment, High Conflict (Top-Right)
    ax.fill_between([50, 100], [50, 50], [100, 100], color='#FEF3C7', alpha=0.5)
    ax.text(75, 80, "QUADRANT II:\nGOVERNANCE-RESTRICTED\nCOMMERCIAL PARTNERSHIP", ha='center', va='center', fontsize=10, fontweight='bold', color='#B45309')
    ax.text(75, 65, "• Christian counseling software\n• Faith-based publishing affiliates\n• Disclosed digital tools\n(Mandatory Board Quarantine)", 
            ha='center', va='center', fontsize=8, color='#78350F')

    # Quadrant 3: Low Alignment, Low Conflict (Bottom-Left)
    ax.fill_between([0, 50], [0, 0], [50, 50], color='#F1F5F9', alpha=0.5)
    ax.text(25, 30, "QUADRANT III:\nSECULAR UTILITY\n(NON-ENDORSEMENT)", ha='center', va='center', fontsize=10, fontweight='bold', color='#475569')
    ax.text(25, 18, "• Administrative office hardware\n• Web hosting & cloud servers\n• Neutral infrastructure\n(Procurement only; No public endorsement)", 
            ha='center', va='center', fontsize=8, color='#334155')

    # Quadrant 4: Low Alignment, High Conflict (Bottom-Right)
    ax.fill_between([50, 100], [0, 0], [50, 50], color='#FEE2E2', alpha=0.6)
    ax.text(75, 30, "QUADRANT IV:\nDIGITAL SIMONY &\nPROHIBITED EXPLOITATION", ha='center', va='center', fontsize=10, fontweight='bold', color='#991B1B')
    ax.text(75, 18, "• Speculative crypto/forex funnels\n• Multi-tier MLM recruitment links\n• Undisclosed tracking cookies\n(STRICTLY PROHIBITED ANATHEMA)", 
            ha='center', va='center', fontsize=8, color='#7F1D1D')

    # Axes styling
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_xlabel("Commercial Conflict of Interest / Commission Sensitivity (0 = Zero, 100 = Aggressive PPS)", fontsize=10, fontweight='bold', labelpad=10)
    ax.set_ylabel("Theological Alignment & Pastoral Mission Centrality (0 = Worldly/Speculative, 100 = Gospel Mission)", fontsize=10, fontweight='bold', labelpad=10)
    ax.set_title("Ministry Ethical Decision Matrix for Commercial & Affiliate Partnerships", fontsize=12, fontweight='bold', pad=15)
    
    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_ministry_ethical_matrix.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_ministry_ethical_matrix.png")

if __name__ == "__main__":
    generate_csv_metrics()
    generate_spectrum_figure()
    generate_matrix_figure()
