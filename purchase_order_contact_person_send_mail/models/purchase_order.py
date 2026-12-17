from odoo import models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def message_post(self, **kwargs):
        for sale in self:
            partner_ids = kwargs.get("partner_ids")

            if (
                partner_ids
                and sale.supplier_contact_id
                and sale.partner_id.id in partner_ids
            ):
                if sale.supplier_contact_id.id not in partner_ids:
                    partner_ids.remove(sale.partner_id.id)
                    partner_ids.append(sale.supplier_contact_id.id)
                elif (
                    sale.supplier_contact_id.id in partner_ids
                    and sale.partner_id.id in partner_ids
                ):
                    partner_ids.remove(sale.partner_id.id)

                kwargs["partner_ids"] = partner_ids

        return super().message_post(**kwargs)
