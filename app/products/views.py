from flask import render_template
from app.products import products_bp

@products_bp.route('/')
def product_list():
    items = ['Laptop', 'Mouse', 'Keyboard']
    return render_template('products/list.html', items=items, title="Товари")

@products_bp.route('/<int:product_id>')
def product_detail(product_id):
    return render_template('products/detail.html', product_id=product_id, title="Деталі товару")