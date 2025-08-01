from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    allowed_location_ids = fields.Many2many(
        'stock.location',
        string='Ubicaciones permitidas'
    )