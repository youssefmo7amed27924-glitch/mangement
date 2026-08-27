from flask import Flask, render_template, request, redirect, url_for

import myproject

app = Flask(__name__)

@app.route('/')
def index():
    items = myproject.get_all_items()
    return render_template('index.html', items=items)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    price = request.form.get('price')
    if name and price:
        myproject.add_item(name, price)
    return redirect(url_for('index'))

@app.route('/delete/<int:item_id>')
def delete(item_id):
    myproject.delete_item(item_id)
    return redirect(url_for('index'))

@app.route('/update', methods=['POST'])
def update():
    item_id = request.form.get('id')
    new_price = request.form.get('price')
    if item_id and new_price:
        myproject.update_item_price(item_id, new_price)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
