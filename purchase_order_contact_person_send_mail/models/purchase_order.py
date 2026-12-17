from odoo import models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    def message_post(self, **kwargs):
        for purchase in self:
            partner_ids = kwargs.get("partner_ids")

            if (
                partner_ids
                and purchase.supplier_contact_id
                and purchase.partner_id.id in partner_ids
            ):
                if purchase.supplier_contact_id.id not in partner_ids:
                    partner_ids.remove(purchase.partner_id.id)
                    partner_ids.append(purchase.supplier_contact_id.id)
                elif (
                    purchase.supplier_contact_id.id in partner_ids
                    and purchase.partner_id.id in partner_ids
                ):
                    partner_ids.remove(purchase.partner_id.id)

                kwargs["partner_ids"] = partner_ids

        return super().message_post(**kwargs)
