from odoo import api, fields, models, tools

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    rating = fields.Selection([
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
    ])

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Adds the 'rating' field to the list of fields loaded into the POS."""
        data = super()._load_pos_data_fields(config_id)
        data += ['rating']
        return data

class ProductProduct(models.Model):
    _inherit = 'product.product'

    rating = fields.Selection(related='product_tmpl_id.rating', string='Rating')
    @api.model
    def _load_pos_data_fields(self, config_id):
        """Adds the 'rating' field to the list of fields loaded into the POS."""
        data = super()._load_pos_data_fields(config_id)
        data += ['rating']
        return data