"""
PrecisionChain Web API v3.1
Flask REST API with blockchain simulation and data marketplace
"""

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

# Import sample data
from sample_data import (
    OMOP_CONCEPTS,
    SAMPLE_PATIENTS,
    SAMPLE_VARIANTS,
    get_sample_stats,
    query_clinical_by_cohort,
    query_variants_by_params,
    get_sample_genotypes
)

# Import blockchain and marketplace
from blockchain import (
    precision_chain,
    data_marketplace,
    get_blockchain_status,
    get_recent_blocks,
    add_data_to_chain,
    mine_block
)

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

# Configuration
DEMO_MODE = True
CHAIN_NAME = "precisionchain"

# ==================== Static File Serving ====================

@app.route('/')
def index():
    """Serve the main dashboard"""
    return send_from_directory('frontend', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    return send_from_directory('frontend', path)

# ==================== Health & Status API ====================

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "ok",
        "demo_mode": DEMO_MODE,
        "blockchain_enabled": True,
        "marketplace_enabled": True,
        "version": "3.1.0"
    })

@app.route('/api/stats')
def get_stats():
    """Get dashboard statistics including marketplace"""
    stats = get_sample_stats()
    marketplace_stats = data_marketplace.get_marketplace_stats()
    
    return jsonify({
        **stats,
        "marketplace": marketplace_stats
    })

# ==================== Blockchain API ====================

@app.route('/api/chain/status')
def chain_status():
    """Get blockchain status"""
    return jsonify(get_blockchain_status())

@app.route('/api/chain/blocks')
def get_blocks():
    """Get recent blocks"""
    limit = request.args.get('limit', 10, type=int)
    blocks = get_recent_blocks(limit)
    return jsonify({
        "blocks": blocks,
        "total": len(precision_chain.chain)
    })

@app.route('/api/chain/block/<int:index>')
def get_block(index):
    """Get a specific block"""
    if index < 0 or index >= len(precision_chain.chain):
        return jsonify({"error": "Block not found"}), 404
    
    return jsonify(precision_chain.chain[index].to_dict())

@app.route('/api/chain/mine', methods=['POST'])
def mine_new_block():
    """Mine pending transactions into a new block"""
    block = mine_block()
    return jsonify({
        "success": True,
        "message": "Block mined successfully",
        "block": block
    })

@app.route('/api/chain/add', methods=['POST'])
def add_to_chain():
    """Add data to the blockchain"""
    data = request.get_json() or {}
    data_type = data.get('type', 'general')
    content = data.get('data', {})
    
    tx_id = add_data_to_chain(data_type, content)
    return jsonify({
        "success": True,
        "transaction_id": tx_id,
        "message": "Data added to pending transactions"
    })

# ==================== Data Marketplace API ====================

@app.route('/api/marketplace/stats')
def marketplace_stats():
    """Get marketplace statistics"""
    return jsonify(data_marketplace.get_marketplace_stats())

@app.route('/api/marketplace/listings')
def get_listings():
    """Get all active listings"""
    data_type = request.args.get('type', None)
    listings = data_marketplace.get_active_listings(data_type)
    return jsonify({
        "listings": listings,
        "total": len(listings)
    })

@app.route('/api/marketplace/listing/<listing_id>')
def get_listing(listing_id):
    """Get a specific listing"""
    if listing_id not in data_marketplace.listings:
        return jsonify({"error": "Listing not found"}), 404
    
    return jsonify(data_marketplace.listings[listing_id].to_dict())

@app.route('/api/marketplace/auctions')
def get_auctions():
    """Get all active auctions"""
    auctions = data_marketplace.get_active_auctions()
    return jsonify({
        "auctions": auctions,
        "total": len(auctions)
    })

@app.route('/api/marketplace/transactions')
def get_transactions():
    """Get transaction history"""
    limit = request.args.get('limit', 20, type=int)
    transactions = data_marketplace.get_transaction_history(limit)
    return jsonify({
        "transactions": transactions,
        "total": len(data_marketplace.transactions)
    })

@app.route('/api/marketplace/users')
def get_users():
    """Get all marketplace users"""
    users = []
    for user_id, info in data_marketplace.users.items():
        users.append({
            "user_id": user_id,
            **info
        })
    return jsonify({
        "users": users,
        "total": len(users)
    })

@app.route('/api/marketplace/user/<user_id>')
def get_user(user_id):
    """Get user information"""
    user = data_marketplace.get_user_info(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)

# ==================== OMOP Concepts API ====================

@app.route('/api/concepts')
def get_concepts():
    """Get available OMOP concepts"""
    domain = request.args.get('domain', None)
    
    concepts = []
    for code, info in OMOP_CONCEPTS.items():
        if domain is None or info['domain'].lower() == domain.lower():
            concepts.append({
                "code": code,
                "name": info['name'],
                "domain": info['domain'],
                "vocabulary": info['vocabulary']
            })
    
    return jsonify({
        "concepts": concepts,
        "total": len(concepts)
    })

# ==================== Clinical Data API ====================

@app.route('/api/clinical/query')
def query_clinical():
    """Query clinical data by OMOP cohort keys"""
    cohort_keys = request.args.get('cohortKeys', '')
    search_keys = request.args.get('searchKeys', '')
    view = request.args.get('view', 'domain')
    
    if not cohort_keys:
        return jsonify({
            "error": "cohortKeys parameter is required",
            "example": "/api/clinical/query?cohortKeys=201826"
        }), 400
    
    results = query_clinical_by_cohort(cohort_keys, search_keys)
    return jsonify({
        "query": {
            "cohortKeys": cohort_keys,
            "searchKeys": search_keys,
            "view": view
        },
        "results": results,
        "count": len(results)
    })

@app.route('/api/clinical/patients')
def get_patients():
    """Get patient list with optional filtering"""
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 20))
    gender = request.args.get('gender', None)
    
    patients = SAMPLE_PATIENTS.copy()
    
    if gender:
        patients = [p for p in patients if p['gender'].lower() == gender.lower()]
    
    start = (page - 1) * limit
    end = start + limit
    paginated = patients[start:end]
    
    return jsonify({
        "patients": paginated,
        "total": len(patients),
        "page": page,
        "limit": limit,
        "pages": (len(patients) + limit - 1) // limit
    })

@app.route('/api/clinical/patient/<patient_id>')
def get_patient(patient_id):
    """Get details for a specific patient"""
    patient = next((p for p in SAMPLE_PATIENTS if p['person_id'] == patient_id), None)
    
    if not patient:
        return jsonify({"error": "Patient not found"}), 404
    
    patient_detail = patient.copy()
    patient_detail['conditions'] = [
        {"code": c, "name": OMOP_CONCEPTS.get(c, {}).get("name", "Unknown")}
        for c in patient['conditions']
    ]
    patient_detail['medications'] = [
        {"code": m, "name": OMOP_CONCEPTS.get(m, {}).get("name", "Unknown")}
        for m in patient['medications']
    ]
    
    return jsonify(patient_detail)

# ==================== Genetic Data API ====================

@app.route('/api/genetic/variants')
def query_variants():
    """Query genetic variants"""
    chromosome = request.args.get('chromosome', None)
    position = request.args.get('position', None)
    maf_min = request.args.get('mafMin', None)
    maf_max = request.args.get('mafMax', None)
    gene = request.args.get('gene', None)
    
    results = query_variants_by_params(chromosome, position, maf_min, maf_max)
    
    if gene:
        results = [v for v in results if gene.lower() in v['gene'].lower()]
    
    return jsonify({
        "query": {
            "chromosome": chromosome,
            "position": position,
            "mafRange": f"{maf_min or 0}-{maf_max or 1}",
            "gene": gene
        },
        "variants": results,
        "count": len(results)
    })

@app.route('/api/genetic/variant/<chromosome>/<position>')
def get_variant_detail(chromosome, position):
    """Get details for a specific variant"""
    variant = next((v for v in SAMPLE_VARIANTS 
                   if v['chromosome'] == chromosome and str(v['position']) == position), None)
    
    if not variant:
        return jsonify({"error": "Variant not found"}), 404
    
    genotypes = get_sample_genotypes(variant, SAMPLE_PATIENTS)
    
    return jsonify({
        "variant": variant,
        "genotypes": genotypes,
        "genotype_counts": {
            "0/0": len([g for g in genotypes if g['genotype'] == '0/0']),
            "0/1": len([g for g in genotypes if g['genotype'] == '0/1']),
            "1/1": len([g for g in genotypes if g['genotype'] == '1/1'])
        }
    })

@app.route('/api/genetic/chromosomes')
def get_chromosomes():
    """Get list of chromosomes with variant counts"""
    chromosomes = {}
    for v in SAMPLE_VARIANTS:
        chrom = v['chromosome']
        if chrom not in chromosomes:
            chromosomes[chrom] = 0
        chromosomes[chrom] += 1
    
    def sort_key(item):
        k = item[0]
        if k.isdigit():
            return (0, int(k))
        return (1, 0)
    
    return jsonify({
        "chromosomes": [
            {"name": k, "variant_count": v * 100}
            for k, v in sorted(chromosomes.items(), key=sort_key)
        ]
    })

@app.route('/api/genetic/genes')
def search_genes():
    """Search for genes"""
    query = request.args.get('q', '').lower()
    
    genes = set(v['gene'] for v in SAMPLE_VARIANTS)
    matching = [g for g in genes if query in g.lower()] if query else list(genes)
    
    return jsonify({
        "genes": matching,
        "count": len(matching)
    })

# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Internal server error"}), 500

# ==================== Main ====================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("  PrecisionChain Web Interface v3.1")
    print("="*60)
    print("  Features:")
    print("    - Blockchain Simulation: Enabled")
    print("    - Data Marketplace: Enabled")
    print("    - Demo Mode: Active")
    print(f"  Server: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
