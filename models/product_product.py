from odoo import models, fields

class ProductProduct(models.Model):
    _inherit = 'product.product'

    allowed_location_ids = fields.Many2many(
        'stock.location',
        string='Ubicaciones permitidas',
        help='Ubicaciones a las que este producto puede ser asignado en recepciones.'
    )