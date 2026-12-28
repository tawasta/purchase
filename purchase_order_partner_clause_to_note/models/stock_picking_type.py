from odoo import fields, models


class StockPickingType(models.Model):
    _inherit = "stock.picking.type"

    use_clause = fields.Boolean(copy=False)
