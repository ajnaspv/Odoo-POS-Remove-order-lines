{
    'name': "POS Product Rating",
    'depends': ['base', 'product','point_of_sale'],
    'version': '20.0.1.0.0',
    'author': "Ajnas P V",
    'license': 'LGPL-3',
    'data': [
        'views/product_template_product_form.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_product_rating/static/src/xml/pos_screen.xml',
        ],
    },
}
