from odoo import models, fields, api

class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    allowed_location_ids = fields.Many2many(
        'stock.location',
        compute='_compute_allowed_locations',
        store=False,
        string='Ubicaciones permitidas'
    )

    @api.depends('product_id')
    def _compute_allowed_locations(self):
        for line in self:
            product = line.product_id
            if product and product.product_tmpl_id:
                line.allowed_location_ids = product.product_tmpl_id.allowed_location_ids
            else:
                line.allowed_location_ids = False
