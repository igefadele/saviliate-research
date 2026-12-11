#!/usr/bin/env python3
"""
SAVILIATE Paper 11: Church Governance & Bylaws for Affiliate Models
==================================================================
Generates:
  - church_governance_bylaws_matrix.csv
  - figure_ecclesiastical_governance_pillars.png (300 DPI)
  - figure_fiduciary_audit_flow.png (300 DPI)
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
    print("[*] Generating church governance bylaws compliance matrix...")
    data = [
        {
            "governance_pillar": "Pillar 1: Structural Segregation & Ban on Private Inurement",
            "statutory_authority": "CAMA 2020 Part F (Sec 838); US IRC 501(c)(3)",
            "theological_mandate": "1 Tim 3:3 (Not greedy for sordid gain); Titus 1:7",
            "operational_mechanism": "Corporate ownership of accounts; 0% commission overrides to pastors",
            "compliance_risk_if_omitted": "Loss of tax-exempt status; civil tax penalties; criminal breach of trust",
            "audit_frequency": "Continuous / Monthly depository review"
        },
        {
            "governance_pillar": "Pillar 2: Independent Board Vetting & Ethical Covenants",
            "statutory_authority": "ECFA Standard 2 (Independent Board Governance)",
            "theological_mandate": "Prov 11:14 (In abundance of counselors there is safety)",
            "operational_mechanism": "Permanent negative list (no predatory credit, crypto, MLMs); utility verification",
            "compliance_risk_if_omitted": "Congregational fraud exposure; catastrophic reputational collapse",
            "audit_frequency": "Pre-contractual vetting prior to link deployment"
        },
        {
            "governance_pillar": "Pillar 3: Dual-Ledger Financial Reporting & Auditing",
            "statutory_authority": "ECFA Standard 3 (Financial Oversight); GAAP Non-Profit Accounting",
            "theological_mandate": "2 Cor 8:20-21 (Honorable before the Lord and in the sight of all)",
            "operational_mechanism": "Sub-ledger segregation from tithes; independent annual CPA audit",
            "compliance_risk_if_omitted": "Fund commingling; donor mistrust; regulatory audit sanctions",
            "audit_frequency": "Quarterly reconciliations & annual external publication"
        },
        {
            "governance_pillar": "Pillar 4: Liturgical Quarantine of Commercial Ads",
            "statutory_authority": "Historical Canon Law; ECFA Standard 7 (Stewardship of Trust)",
            "theological_mandate": "John 2:16 (Do not make my Father's house a house of merchandise)",
            "operational_mechanism": "Total pulpit ban; physical separation of preaching and digital footnotes",
            "compliance_risk_if_omitted": "Desecration of worship; digital simony; spiritual alienation",
            "audit_frequency": "Continuous editorial and liturgical review"
        }
    ]
    df = pd.DataFrame(data)
    df.to_csv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "church_governance_bylaws_matrix.csv"), index=False)
    print(f"[+] Saved church_governance_bylaws_matrix.csv ({len(df)} rows)")


def generate_pillars_figure():
    print("[*] Generating Figure 1: Four Pillars of Ecclesiastical Governance (300 DPI)...")
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=300)
    ax.axis('off')
    
    # Roof Banner
    roof_box = patches.FancyBboxPatch((0.10, 0.82), 0.80, 0.12, boxstyle="round,pad=0.03", 
                                      facecolor='#1E293B', edgecolor='#0F172A', linewidth=2)
    ax.add_patch(roof_box)
    ax.text(0.50, 0.89, "ECCLESIASTICAL GOVERNANCE & FINANCIAL INTEGRITY FRAMEWORK", 
            ha='center', va='center', fontsize=12, fontweight='bold', color='#FFFFFF')
    ax.text(0.50, 0.84, "Normative Standards for Faith-Based Creator Monetization (ECFA & Statutory Alignment)", 
            ha='center', va='center', fontsize=9.5, color='#94A3B8')

    # Four Pillars (Vertical Columns)
    pillars = [
        {
            "x": 0.08, "w": 0.19, "col": "#EFF6FF", "bcol": "#1D4ED8", "tcol": "#1E3A8A",
            "title": "PILLAR 1\nSTRUCTURAL\nSEGREGATION",
            "content": "• Absolute Ban on\n  Private Inurement\n• Zero Commission\n  Overrides to Pastors\n• Corporate Account\n  Ownership\n• Fixed Salaries Only\n(CAMA 2020 / 501c3)"
        },
        {
            "x": 0.30, "w": 0.19, "col": "#F0FDF4", "bcol": "#15803D", "tcol": "#14532D",
            "title": "PILLAR 2\nINDEPENDENT\nBOARD VETTING",
            "content": "• Independent Elder /\n  Trustee Gatekeeping\n• Permanent Negative\n  List (Crypto, MLMs)\n• 'Utility-First' Rule:\n  Genuine Use Required\n• Written Covenants\n(ECFA Standard 2)"
        },
        {
            "x": 0.52, "w": 0.19, "col": "#FFFBEB", "bcol": "#B45309", "tcol": "#78350F",
            "title": "PILLAR 3\nDUAL-LEDGER\nTRANSPARENCY",
            "content": "• Dedicated Affiliate\n  Sub-Ledgers\n• Complete Isolation\n  from Sacred Tithes\n• Annual Independent\n  CPA Public Audit\n• Form 990 / CAMA Disclosed\n(ECFA Standard 3)"
        },
        {
            "x": 0.74, "w": 0.19, "col": "#FEF2F2", "bcol": "#B91C1C", "tcol": "#991B1B",
            "title": "PILLAR 4\nLITURGICAL\nQUARANTINE",
            "content": "• Zero Commercial\n  Mentions from Pulpit\n• Sacred Space Cleanse\n  (John 2:16)\n• Delineated Media\n  Footnotes Only\n• Conspicuous Native\n  #AffiliateAd Tags\n(Acts 8 Simony Shield)"
        }
    ]

    for p in pillars:
        box = patches.FancyBboxPatch((p["x"], 0.22), p["w"], 0.55, boxstyle="round,pad=0.02", 
                                     facecolor=p["col"], edgecolor=p["bcol"], linewidth=2)
        ax.add_patch(box)
        ax.text(p["x"] + p["w"]/2, 0.68, p["title"], ha='center', va='center', 
                fontsize=10, fontweight='bold', color=p["tcol"], linespacing=1.2)
        ax.plot([p["x"]+0.02, p["x"]+p["w"]-0.02], [0.60, 0.60], color=p["bcol"], linestyle='-', linewidth=1)
        ax.text(p["x"] + 0.02, 0.40, p["content"], ha='left', va='center', 
                fontsize=8.5, color='#1E293B', linespacing=1.4)

    # Foundation Base Box
    base_box = patches.FancyBboxPatch((0.08, 0.06), 0.85, 0.12, boxstyle="round,pad=0.03", 
                                      facecolor='#0F172A', edgecolor='#020617', linewidth=2)
    ax.add_patch(base_box)
    ax.text(0.50, 0.13, "BIBLICAL & FIDUCIARY FOUNDATION: PASTORAL INTEGRITY", 
            ha='center', va='center', fontsize=11, fontweight='bold', color='#FFFFFF')
    ax.text(0.50, 0.08, "'Taking pains to do what is honorable not only before the Lord but also in the sight of all people' (2 Cor 8:21; 1 Tim 3:2-3)", 
            ha='center', va='center', fontsize=9, color='#94A3B8')

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_ecclesiastical_governance_pillars.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_ecclesiastical_governance_pillars.png")


def generate_audit_flowchart():
    print("[*] Generating Figure 2: Fiduciary Audit Flowchart (300 DPI)...")
    fig, ax = plt.subplots(figsize=(11, 7), dpi=300)
    ax.axis('off')
    
    # Step 1: Proposal
    b1 = patches.FancyBboxPatch((0.35, 0.85), 0.30, 0.10, boxstyle="round,pad=0.02",
                                facecolor='#F1F5F9', edgecolor='#475569', linewidth=1.5)
    ax.add_patch(b1)
    ax.text(0.50, 0.90, "1. Commercial Affiliate Proposed\n(Media Creator / Partner)", 
            ha='center', va='center', fontsize=9.5, fontweight='bold', color='#1E293B')

    ax.annotate('', xy=(0.50, 0.73), xytext=(0.50, 0.85),
                arrowprops=dict(facecolor='#475569', width=1.5, headwidth=6))

    # Step 2: Negative List Check
    b2 = patches.FancyBboxPatch((0.25, 0.60), 0.50, 0.13, boxstyle="round,pad=0.02",
                                facecolor='#FFFBEB', edgecolor='#D97706', linewidth=1.5)
    ax.add_patch(b2)
    ax.text(0.50, 0.68, "2. Ethical Vetting: Negative Category Screen?", ha='center', va='center', 
            fontsize=10, fontweight='bold', color='#78350F')
    ax.text(0.50, 0.63, "Is product crypto, MLM, predatory credit, or unverified medicine?", 
            ha='center', va='center', fontsize=8.5, color='#92400E')

    # Decision Branches from Step 2
    # YES -> REJECT
    ax.annotate('', xy=(0.10, 0.66), xytext=(0.25, 0.66),
                arrowprops=dict(facecolor='#DC2626', width=1.5, headwidth=6))
    ax.text(0.17, 0.70, "YES", fontsize=9, fontweight='bold', color='#DC2626')
    b_reject1 = patches.FancyBboxPatch((0.02, 0.58), 0.08, 0.16, boxstyle="round,pad=0.02",
                                       facecolor='#FEE2E2', edgecolor='#DC2626', linewidth=1.5)
    ax.add_patch(b_reject1)
    ax.text(0.06, 0.66, "REJECT\nANATHEMA", ha='center', va='center', fontsize=8.5, fontweight='bold', color='#991B1B')

    # NO -> Step 3
    ax.annotate('', xy=(0.50, 0.48), xytext=(0.50, 0.60),
                arrowprops=dict(facecolor='#16A34A', width=1.5, headwidth=6))
    ax.text(0.52, 0.54, "NO (Passes Category Screen)", fontsize=8.5, fontweight='bold', color='#16A34A')

    # Step 3: Utility & Depository Check
    b3 = patches.FancyBboxPatch((0.25, 0.35), 0.50, 0.13, boxstyle="round,pad=0.02",
                                facecolor='#EFF6FF', edgecolor='#2563EB', linewidth=1.5)
    ax.add_patch(b3)
    ax.text(0.50, 0.43, "3. Fiduciary Structure & Utility Evaluation", ha='center', va='center', 
            fontsize=10, fontweight='bold', color='#1E40AF')
    ax.text(0.50, 0.38, "Active personal use verified? Payout account 100% corporate non-profit?", 
            ha='center', va='center', fontsize=8.5, color='#1E3A8A')

    # NO -> REJECT
    ax.annotate('', xy=(0.10, 0.41), xytext=(0.25, 0.41),
                arrowprops=dict(facecolor='#DC2626', width=1.5, headwidth=6))
    ax.text(0.17, 0.45, "NO", fontsize=9, fontweight='bold', color='#DC2626')
    b_reject2 = patches.FancyBboxPatch((0.02, 0.33), 0.08, 0.16, boxstyle="round,pad=0.02",
                                       facecolor='#FEE2E2', edgecolor='#DC2626', linewidth=1.5)
    ax.add_patch(b_reject2)
    ax.text(0.06, 0.41, "REJECT\nPRIVATE\nBENEFIT", ha='center', va='center', fontsize=8, fontweight='bold', color='#991B1B')

    # YES -> Step 4 (Approval)
    ax.annotate('', xy=(0.50, 0.23), xytext=(0.50, 0.35),
                arrowprops=dict(facecolor='#16A34A', width=1.5, headwidth=6))
    ax.text(0.52, 0.29, "YES (Approved)", fontsize=8.5, fontweight='bold', color='#16A34A')

    # Step 4: Approved Deployment
    b4 = patches.FancyBboxPatch((0.20, 0.06), 0.60, 0.17, boxstyle="round,pad=0.02",
                                facecolor='#DCFCE7', edgecolor='#16A34A', linewidth=2)
    ax.add_patch(b4)
    ax.text(0.50, 0.18, "4. APPROVED DEPLOYMENT UNDER MANDATORY COVENANTS", ha='center', va='center', 
            fontsize=10, fontweight='bold', color='#14532D')
    ax.text(0.50, 0.11, "• Conspicuous upfront disclosure: '#AffiliatePartner supports ministry media'\n"
                         "• Absolute Pulpit Quarantine: Strictly banned from Sunday sermon/liturgy\n"
                         "• Revenue routed to Sub-Ledger 4100; Quarterly audit review",
            ha='center', va='center', fontsize=8, color='#166534', linespacing=1.3)

    plt.tight_layout()
    plt.savefig(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figures", "figure_fiduciary_audit_flow.png"), dpi=300)
    plt.close()
    print("[+] Saved figure_fiduciary_audit_flow.png")

if __name__ == "__main__":
    generate_csv_metrics()
    generate_pillars_figure()
    generate_audit_flowchart()
