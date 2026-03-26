from flask import Flask, jsonify, request, abort
import json
import os

app = Flask(__name__)

# Load customers from JSON file - Fixed for BOM issue
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')

with open(DATA_FILE, 'r', encoding='utf-8-sig') as f:   # <-- This fixes the BOM error
    CUSTOMERS = json.load(f)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"})

@app.route('/api/customers', methods=['GET'])
def get_customers():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))
    start = (page - 1) * limit
    end = start + limit
    data = CUSTOMERS[start:end]
    return jsonify({
        "data": data,
        "total": len(CUSTOMERS),
        "page": page,
        "limit": limit
    })

@app.route('/api/customers/<string:customer_id>', methods=['GET'])
def get_customer(customer_id):
    for customer in CUSTOMERS:
        if customer.get('customer_id') == customer_id:
            return jsonify(customer)
    abort(404, description="Customer not found")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)