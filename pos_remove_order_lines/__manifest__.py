{
    'name': 'POS Remove Order Lines',
    'depends': ['base', 'point_of_sale'],
    'version': '20.0.1.0.0',
    'author': "Ajnas P V",
    'license': 'LGPL-3',
    # 'data': [
    #     'views/product_template_product_form.xml',
    #     'views/pos_order_receipt.xml',
    # ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_remove_order_lines/static/src/xml/pos_order_line.xml',
            'pos_remove_order_lines/static/src/js/orderline.js',
        ],
    },
}