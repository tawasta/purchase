from odoo import fields, models


class StockPickingType(models.Model):
    _inherit = "stock.picking.type"

    use_clause = fields.Boolean(copy=False)

    purchase_clause = fields.Many2one(
        "partner.clause",
        string="Purchase clause",
        copy=False,
        default=False,
        domain=[("used_for", "=", "purchase")],
    )
