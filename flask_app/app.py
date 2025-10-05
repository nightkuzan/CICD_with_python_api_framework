from flask import Flask, jsonify, request, abort

app = Flask(__name__)
items = []

@app.route('/items/', methods=['POST'])
def create_item():
    item = request.json
    items.append(item)
    return jsonify(item), 201

@app.route('/items/', methods=['GET'])
def get_items():
    return jsonify(items)

@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    for item in items:
        if item['id'] == item_id:
            return jsonify(item)
    abort(404)

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    for idx, item in enumerate(items):
        if item['id'] == item_id:
            items[idx] = request.json
            return jsonify(items[idx])
    abort(404)

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    for idx, item in enumerate(items):
        if item['id'] == item_id:
            del items[idx]
            return jsonify({'ok': True})
    abort(404)

if __name__ == '__main__':
    app.run(debug=True)
