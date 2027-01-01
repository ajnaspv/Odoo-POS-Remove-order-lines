from odoo import api, fields, models

class PosSession(models.Model):
    _inherit = 'pos.session'

    def _loader_params_product_product(self):
        """Override this method to load the params product of the session"""
        result = super()._loader_params_product_product()
        result['search_params']['fields'].append('rating')
        return result