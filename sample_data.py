"""
Sample data for PrecisionChain Demo Mode
Provides realistic mock data when MultiChain is not available
"""

import random
from datetime import datetime, timedelta
from typing import List, Dict, Any, cast

# Sample OMOP Concept Codes with descriptions
OMOP_CONCEPTS = {
    # Conditions
    "201826": {"name": "Type 2 Diabetes Mellitus", "domain": "Condition", "vocabulary": "SNOMED"},
    "4019055": {"name": "Essential Hypertension", "domain": "Condition", "vocabulary": "SNOMED"},
    "313217": {"name": "Atrial Fibrillation", "domain": "Condition", "vocabulary": "SNOMED"},
    "4185932": {"name": "Heart Failure", "domain": "Condition", "vocabulary": "SNOMED"},
    "255573": {"name": "Chronic Kidney Disease", "domain": "Condition", "vocabulary": "SNOMED"},
    "4112853": {"name": "Obesity", "domain": "Condition", "vocabulary": "SNOMED"},
    "317009": {"name": "Asthma", "domain": "Condition", "vocabulary": "SNOMED"},
    "4182210": {"name": "Coronary Artery Disease", "domain": "Condition", "vocabulary": "SNOMED"},
    
    # Drugs
    "1308216": {"name": "Metformin", "domain": "Drug", "vocabulary": "RxNorm"},
    "1332418": {"name": "Lisinopril", "domain": "Drug", "vocabulary": "RxNorm"},
    "1386957": {"name": "Atorvastatin", "domain": "Drug", "vocabulary": "RxNorm"},
    "40163924": {"name": "Aspirin", "domain": "Drug", "vocabulary": "RxNorm"},
    "1549686": {"name": "Metoprolol", "domain": "Drug", "vocabulary": "RxNorm"},
    "1510202": {"name": "Omeprazole", "domain": "Drug", "vocabulary": "RxNorm"},
    
    # Procedures
    "4097064": {"name": "ECG - 12 Lead", "domain": "Procedure", "vocabulary": "SNOMED"},
    "4128331": {"name": "Blood Glucose Measurement", "domain": "Procedure", "vocabulary": "SNOMED"},
    "4016295": {"name": "Lipid Panel", "domain": "Procedure", "vocabulary": "SNOMED"},
    "4263120": {"name": "HbA1c Measurement", "domain": "Procedure", "vocabulary": "SNOMED"},
    
    # Measurements
    "3004249": {"name": "Systolic Blood Pressure", "domain": "Measurement", "vocabulary": "LOINC"},
    "3012888": {"name": "Diastolic Blood Pressure", "domain": "Measurement", "vocabulary": "LOINC"},
    "3038553": {"name": "Body Mass Index", "domain": "Measurement", "vocabulary": "LOINC"},
}

# Sample Patient Demographics
def generate_sample_patients(n=50):
    """Generate sample patient demographics"""
    first_names_m = ["James", "Robert", "Michael", "William", "David", "Richard", "Joseph", "Thomas", "Charles", "Daniel"]
    first_names_f = ["Mary", "Patricia", "Jennifer", "Linda", "Elizabeth", "Barbara", "Susan", "Jessica", "Sarah", "Karen"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"]
    ethnicities = ["White", "Black or African American", "Asian", "Hispanic or Latino", "Other"]
    
    # Get condition and drug codes
    condition_codes = [k for k, v in OMOP_CONCEPTS.items() if v["domain"] == "Condition"]
    drug_codes = [k for k, v in OMOP_CONCEPTS.items() if v["domain"] == "Drug"]
    
    patients = []
    for i in range(1, n + 1):
        is_male = random.random() > 0.5
        first_name = random.choice(first_names_m if is_male else first_names_f)
        last_name = random.choice(last_names)
        
        birth_year = random.randint(1940, 2000)
        birth_date = datetime(birth_year, random.randint(1, 12), random.randint(1, 28))
        age = 2024 - birth_year
        
        patients.append({
            "person_id": f"P{i:04d}",
            "first_name": first_name,
            "last_name": last_name,
            "gender": "Male" if is_male else "Female",
            "birth_date": birth_date.strftime("%Y-%m-%d"),
            "age": age,
            "ethnicity": random.choice(ethnicities),
            "conditions": random.sample(condition_codes, random.randint(1, 4)),
            "medications": random.sample(drug_codes, random.randint(1, 3))
        })
    return patients

SAMPLE_PATIENTS = generate_sample_patients(50)

# Sample Genetic Variants
SAMPLE_VARIANTS = [
    {
        "chromosome": "1",
        "position": 15211,
        "ref": "T",
        "alt": "G",
        "rsid": "rs201106462",
        "maf": 0.0032,
        "gene": "WASH7P",
        "consequence": "intron_variant",
        "clinvar": "Benign"
    },
    {
        "chromosome": "1",
        "position": 69511,
        "ref": "A",
        "alt": "G",
        "rsid": "rs75062661",
        "maf": 0.1847,
        "gene": "OR4F5",
        "consequence": "missense_variant",
        "clinvar": "Uncertain significance"
    },
    {
        "chromosome": "2",
        "position": 227896,
        "ref": "C",
        "alt": "T",
        "rsid": "rs6545970",
        "maf": 0.0521,
        "gene": "FAM110C",
        "consequence": "synonymous_variant",
        "clinvar": "Benign"
    },
    {
        "chromosome": "7",
        "position": 117199563,
        "ref": "G",
        "alt": "A",
        "rsid": "rs113488022",
        "maf": 0.0012,
        "gene": "CFTR",
        "consequence": "missense_variant",
        "clinvar": "Pathogenic"
    },
    {
        "chromosome": "11",
        "position": 5248232,
        "ref": "T",
        "alt": "A",
        "rsid": "rs334",
        "maf": 0.0824,
        "gene": "HBB",
        "consequence": "missense_variant",
        "clinvar": "Pathogenic/Likely pathogenic"
    },
    {
        "chromosome": "13",
        "position": 32929387,
        "ref": "A",
        "alt": "C",
        "rsid": "rs80357713",
        "maf": 0.0001,
        "gene": "BRCA2",
        "consequence": "frameshift_variant",
        "clinvar": "Pathogenic"
    },
    {
        "chromosome": "17",
        "position": 43092919,
        "ref": "G",
        "alt": "A",
        "rsid": "rs80357906",
        "maf": 0.0002,
        "gene": "BRCA1",
        "consequence": "nonsense_variant",
        "clinvar": "Pathogenic"
    },
    {
        "chromosome": "19",
        "position": 44908684,
        "ref": "T",
        "alt": "C",
        "rsid": "rs429358",
        "maf": 0.1523,
        "gene": "APOE",
        "consequence": "missense_variant",
        "clinvar": "Risk factor"
    },
    {
        "chromosome": "X",
        "position": 154360798,
        "ref": "G",
        "alt": "A",
        "rsid": "rs137852524",
        "maf": 0.0003,
        "gene": "F8",
        "consequence": "missense_variant",
        "clinvar": "Pathogenic"
    }
]

# Generate sample genotypes for patients
def get_sample_genotypes(variant, patients):
    """Generate sample genotypes for a variant across patients"""
    genotypes = []
    for patient in patients[:20]:
        maf = variant["maf"]
        rand_val = random.random()
        if rand_val < (1 - maf) ** 2:
            gt = "0/0"
        elif rand_val < (1 - maf) ** 2 + 2 * maf * (1 - maf):
            gt = "0/1"
        else:
            gt = "1/1"
        
        genotypes.append({
            "person_id": patient["person_id"],
            "genotype": gt
        })
    return genotypes

# Sample Statistics
def get_sample_stats():
    """Get sample statistics for the dashboard"""
    male_count = len([p for p in SAMPLE_PATIENTS if p["gender"] == "Male"])
    female_count = len([p for p in SAMPLE_PATIENTS if p["gender"] == "Female"])
    
    age_0_20 = len([p for p in SAMPLE_PATIENTS if p["age"] <= 20])
    age_21_40 = len([p for p in SAMPLE_PATIENTS if 21 <= p["age"] <= 40])
    age_41_60 = len([p for p in SAMPLE_PATIENTS if 41 <= p["age"] <= 60])
    age_61_80 = len([p for p in SAMPLE_PATIENTS if 61 <= p["age"] <= 80])
    age_80_plus = len([p for p in SAMPLE_PATIENTS if p["age"] > 80])
    
    total_conditions = sum(len(cast(List[str], p.get("conditions", []))) for p in SAMPLE_PATIENTS)
    total_medications = sum(len(cast(List[str], p.get("medications", []))) for p in SAMPLE_PATIENTS)
    
    return {
        "total_patients": len(SAMPLE_PATIENTS),
        "total_variants": len(SAMPLE_VARIANTS) * 1000,
        "total_conditions": total_conditions,
        "total_medications": total_medications,
        "gender_distribution": {
            "Male": male_count,
            "Female": female_count
        },
        "age_distribution": {
            "0-20": age_0_20,
            "21-40": age_21_40,
            "41-60": age_41_60,
            "61-80": age_61_80,
            "80+": age_80_plus
        },
        "top_conditions": [
            {"code": "201826", "name": "Type 2 Diabetes Mellitus", "count": 18},
            {"code": "4019055", "name": "Essential Hypertension", "count": 24},
            {"code": "4112853", "name": "Obesity", "count": 15},
            {"code": "313217", "name": "Atrial Fibrillation", "count": 8},
            {"code": "317009", "name": "Asthma", "count": 12}
        ]
    }

def query_clinical_by_cohort(cohort_keys, search_keys=None):
    """Query patients by OMOP cohort keys"""
    results = []
    keys_list = cohort_keys.split(",")
    
    for patient in SAMPLE_PATIENTS:
        has_cohort = any(k in cast(List[str], patient.get("conditions", [])) for k in keys_list)
        
        if has_cohort:
            patient_data = {
                "person_id": patient["person_id"],
                "name": f"{patient['first_name']} {patient['last_name']}",
                "gender": patient["gender"],
                "age": patient["age"],
                "conditions": [
                    {"code": c, "name": OMOP_CONCEPTS.get(c, {}).get("name", "Unknown")}
                    for c in patient["conditions"]
                ],
                "medications": [
                    {"code": m, "name": OMOP_CONCEPTS.get(m, {}).get("name", "Unknown")}
                    for m in patient["medications"]
                ]
            }
            results.append(patient_data)
    
    return results

def query_variants_by_params(chromosome=None, position=None, maf_min=None, maf_max=None):
    """Query variants by parameters"""
    results = []
    
    for v in SAMPLE_VARIANTS:
        if chromosome and v["chromosome"] != chromosome:
            continue
        
        if position and str(v["position"]) != str(position):+
            continue
        
        if maf_min is not None:
            try:
                if v["maf"] < float(maf_min):
                    continue
            except (ValueError, TypeError):
                pass
        
        if maf_max is not None:
            try:
                if v["maf"] > float(maf_max):
                    continue
            except (ValueError, TypeError):
                pass
        
        results.append(v)
    
    return results
