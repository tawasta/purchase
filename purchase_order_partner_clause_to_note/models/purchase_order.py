from odoo import api, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.onchange("partner_id", "company_id")
    def onchange_partner_id(self):
        result = super().onchange_partner_id()

        partner = self.partner_id
        purchase_clause = partner.purchase_clause or ""

        if (
            partner
            and purchase_clause
            and purchase_clause.used_for == "purchase"
            and self.picking_type_id.use_clause
        ):
            if self.notes:
                self.notes += "{}{}".format("\n", purchase_clause.clause)
            else:
                self.notes = f"{purchase_clause.clause}"

        return result

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            partner_id = vals.get("partner_id")
            partner = self.env["res.partner"].search([("id", "=", partner_id)])
            picking_type_id = vals.get("picking_type_id")
            picking_type = self.env["stock.picking.type"].browse(picking_type_id)

            if picking_type.purchase_clause:
                if vals.get("notes"):
                    vals["notes"] += "{}{}".format(
                        "\n", picking_type.purchase_clause.clause
                    )
                else:
                    vals["notes"] = f"{picking_type.purchase_clause.clause}"
            elif (
                partner
                and partner.purchase_clause
                and partner.purchase_clause.used_for == "purchase"
                and picking_type.use_clause
            ):
                if vals.get("notes"):
                    vals["notes"] += "{}{}".format("\n", partner.purchase_clause.clause)
                else:
                    vals["notes"] = (
                        partner.purchase_clause
                        and f"{partner.purchase_clause.clause}"
                        or ""
                    )
            else:
                pass

        return super().create(vals_list)

    def write(self, vals):
        picking_type_id = vals.get("picking_type_id")
        picking_type = self.env["stock.picking.type"].browse(picking_type_id)

        if picking_type_id and picking_type.purchase_clause:
            if self.notes:
                self.notes += "{}{}".format("\n", picking_type.purchase_clause.clause)
            else:
                self.notes = f"{picking_type.purchase_clause.clause}"

        return super().write(vals)
