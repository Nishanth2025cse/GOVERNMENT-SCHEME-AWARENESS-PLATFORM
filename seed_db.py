"""
seed_db.py
Run once to populate MongoDB with sample government schemes.

Usage:
    python seed_db.py
"""

import os
import sys
from pathlib import Path

# Allow running as a standalone script
sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')

import django
django.setup()

from mongo_client import get_collection


SCHEMES = [
    {
        "scheme_id": "PM_KISAN_001",
        "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "description": "Income support of ₹6,000 per year in three equal instalments to small and marginal farmer families.",
        "category": "agriculture",
        "benefits": "₹6,000/year directly to bank account in 3 instalments of ₹2,000 each.",
        "documents_required": ["Aadhaar Card", "Land Records", "Bank Passbook"],
        "application_link": "https://pmkisan.gov.in",
        "eligibility": {
            "min_age": 18,
            "max_age": 100,
            "occupations": ["farmer"],
            "max_income": 0,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "PMAY_002",
        "name": "Pradhan Mantri Awas Yojana (Urban)",
        "description": "Affordable housing for urban poor through credit-linked subsidy scheme.",
        "category": "housing",
        "benefits": "Interest subsidy up to ₹2.67 lakh on home loans for EWS/LIG/MIG categories.",
        "documents_required": ["Aadhaar Card", "Income Certificate", "Bank Statement"],
        "application_link": "https://pmaymis.gov.in",
        "eligibility": {
            "min_age": 21,
            "max_age": 65,
            "occupations": ["all"],
            "max_income": 1800000,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "AYUSH_003",
        "name": "Ayushman Bharat – PM Jan Arogya Yojana",
        "description": "Health insurance cover of ₹5 lakh per family per year for secondary and tertiary hospitalisation.",
        "category": "health",
        "benefits": "₹5 lakh health insurance per family per year at empanelled hospitals.",
        "documents_required": ["Aadhaar Card", "Ration Card", "SECC Data"],
        "application_link": "https://pmjay.gov.in",
        "eligibility": {
            "min_age": 0,
            "max_age": 100,
            "occupations": ["all"],
            "max_income": 200000,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "PMSBY_004",
        "name": "Pradhan Mantri Suraksha Bima Yojana",
        "description": "Accidental death and disability insurance cover for ₹2 lakh at just ₹20/year.",
        "category": "general",
        "benefits": "₹2 lakh for accidental death/permanent disability; ₹1 lakh for partial disability.",
        "documents_required": ["Aadhaar Card", "Bank Account"],
        "application_link": "https://jansuraksha.gov.in",
        "eligibility": {
            "min_age": 18,
            "max_age": 70,
            "occupations": ["all"],
            "max_income": 0,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "MUDRA_005",
        "name": "Pradhan Mantri MUDRA Yojana",
        "description": "Micro-finance loans for non-farm small/micro enterprises under Shishu, Kishor, and Tarun categories.",
        "category": "business",
        "benefits": "Loans up to ₹10 lakh without collateral — Shishu (up to ₹50k), Kishor (₹50k–5L), Tarun (₹5L–10L).",
        "documents_required": ["Aadhaar Card", "Business Plan", "Bank Statement", "PAN Card"],
        "application_link": "https://mudra.org.in",
        "eligibility": {
            "min_age": 18,
            "max_age": 65,
            "occupations": ["self_employed", "business_owner"],
            "max_income": 0,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "NSP_006",
        "name": "National Scholarship Portal (Central Schemes)",
        "description": "Scholarships for students from minority, OBC, SC/ST communities for pre/post-matric education.",
        "category": "education",
        "benefits": "Annual scholarship ranging from ₹1,000 to ₹20,000 depending on level and category.",
        "documents_required": ["Aadhaar Card", "Income Certificate", "Marksheets", "Bank Passbook"],
        "application_link": "https://scholarships.gov.in",
        "eligibility": {
            "min_age": 6,
            "max_age": 30,
            "occupations": ["student"],
            "max_income": 250000,
            "locations": "all",
            "categories": ["education", "sc_st", "general"],
        },
    },
    {
        "scheme_id": "BBBP_007",
        "name": "Beti Bachao Beti Padhao",
        "description": "Scheme to address the declining Child Sex Ratio and promote welfare of the girl child.",
        "category": "women",
        "benefits": "Financial aid, awareness campaigns, scholarships and education support for girl child.",
        "documents_required": ["Birth Certificate", "Aadhaar Card", "Bank Account"],
        "application_link": "https://wcd.nic.in/bbbp-schemes",
        "eligibility": {
            "min_age": 0,
            "max_age": 21,
            "occupations": ["all"],
            "max_income": 0,
            "locations": "all",
            "categories": ["women", "general"],
        },
    },
    {
        "scheme_id": "PMKVY_008",
        "name": "Pradhan Mantri Kaushal Vikas Yojana (PMKVY)",
        "description": "Skill training and certification for youth to enhance employability.",
        "category": "general",
        "benefits": "Free skill training + ₹8,000 reward on certification + placement assistance.",
        "documents_required": ["Aadhaar Card", "Educational Certificates", "Bank Account"],
        "application_link": "https://pmkvyofficial.org",
        "eligibility": {
            "min_age": 15,
            "max_age": 35,
            "occupations": ["unemployed", "daily_wage", "student"],
            "max_income": 300000,
            "locations": "all",
            "categories": "all",
        },
    },
    {
        "scheme_id": "IGNOPS_009",
        "name": "Indira Gandhi National Old Age Pension Scheme",
        "description": "Monthly pension for senior citizens living below the poverty line.",
        "category": "senior_citizen",
        "benefits": "₹200/month for 60-79 age group; ₹500/month for 80+ years.",
        "documents_required": ["Aadhaar Card", "Age Proof", "BPL Card", "Bank Passbook"],
        "application_link": "https://nsap.nic.in",
        "eligibility": {
            "min_age": 60,
            "max_age": 100,
            "occupations": ["all"],
            "max_income": 100000,
            "locations": "all",
            "categories": ["senior_citizen", "general"],
        },
    },
    {
        "scheme_id": "DBTL_010",
        "name": "Pradhan Mantri Ujjwala Yojana",
        "description": "Free LPG connections to women from Below Poverty Line (BPL) households.",
        "category": "women",
        "benefits": "Free LPG connection + first refill + hotplate for BPL women.",
        "documents_required": ["Aadhaar Card", "BPL Ration Card", "Bank Account"],
        "application_link": "https://pmuy.gov.in",
        "eligibility": {
            "min_age": 18,
            "max_age": 100,
            "occupations": ["homemaker", "daily_wage", "farmer", "unemployed"],
            "max_income": 100000,
            "locations": "all",
            "categories": ["women", "sc_st", "general"],
        },
    },
    {
        "scheme_id": "TN_MOVAHLUR_011",
        "name": "Tamil Nadu Amma Two Wheeler Scheme",
        "description": "Subsidised two-wheeler loans for working women in Tamil Nadu.",
        "category": "women",
        "benefits": "Up to ₹75,000 loan with 50% subsidy (max ₹25,000) for working women.",
        "documents_required": ["Aadhaar Card", "Income Certificate", "Employment Proof", "Bank Account"],
        "application_link": "https://tnlegalservices.tn.gov.in",
        "eligibility": {
            "min_age": 18,
            "max_age": 45,
            "occupations": ["salaried", "self_employed", "daily_wage"],
            "max_income": 200000,
            "locations": ["Tamil Nadu"],
            "categories": ["women"],
        },
    },
    {
        "scheme_id": "SCST_SCHOLARSHIP_012",
        "name": "Post-Matric Scholarship for SC/ST Students",
        "description": "Financial assistance to SC/ST students pursuing post-matriculation courses.",
        "category": "sc_st",
        "benefits": "Full tuition fee reimbursement + maintenance allowance up to ₹1,200/month.",
        "documents_required": ["Aadhaar Card", "Caste Certificate", "Income Certificate", "Marksheets", "Bank Account"],
        "application_link": "https://scholarships.gov.in",
        "eligibility": {
            "min_age": 14,
            "max_age": 35,
            "occupations": ["student"],
            "max_income": 250000,
            "locations": "all",
            "categories": ["sc_st"],
        },
    },
    {
        "scheme_id": "DISABILITY_013",
        "name": "Assistance to Disabled Persons (ADIP Scheme)",
        "description": "Aids and appliances to disabled persons of low income to help them lead productive life.",
        "category": "disability",
        "benefits": "Free aids/appliances worth up to ₹20,000 — wheelchair, hearing aid, prosthetics etc.",
        "documents_required": ["Aadhaar Card", "Disability Certificate (40%+)", "Income Certificate", "Bank Account"],
        "application_link": "https://alimco.in",
        "eligibility": {
            "min_age": 0,
            "max_age": 100,
            "occupations": ["all"],
            "max_income": 200000,
            "locations": "all",
            "categories": ["disability", "general"],
        },
    },
]


def seed():
    collection = get_collection('schemes')

    # Drop existing data to avoid duplicates on re-run
    collection.drop()

    # Create indexes for faster querying
    collection.create_index('eligibility.min_age')
    collection.create_index('eligibility.max_age')
    collection.create_index('eligibility.occupations')
    collection.create_index('eligibility.categories')
    collection.create_index('eligibility.locations')

    result = collection.insert_many(SCHEMES)
    print(f"Successfully inserted {len(result.inserted_ids)} schemes into MongoDB.")
    print(f"Database: govt_schemes_db  |  Collection: schemes")


if __name__ == '__main__':
    seed()
