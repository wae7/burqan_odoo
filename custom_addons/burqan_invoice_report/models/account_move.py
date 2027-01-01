from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _get_name_invoice_report(self):
        self.ensure_one()
        report_name = super()._get_name_invoice_report()
        # Keep the JoFotara report after the invoice is sent, so the QR stays intact.
        if report_name == 'l10n_jo_edi.report_invoice_document':
            return report_name
        if self.move_type in ('out_invoice', 'out_refund'):
            return 'burqan_invoice_report.report_invoice_document_burqan'
        return report_name

    def get_burqan_invoice_type_label(self):
        """Return the Arabic invoice-type label for the selected payment method."""
        self.ensure_one()
        payment_kind = self._get_burqan_payment_method_kind()
        if payment_kind == 'cash':
            return 'فاتورة نقدية'
        if payment_kind == 'credit':
            return 'فاتورة ذمم'
        return ''

    def _get_burqan_payment_method_kind(self):
        """Classify the invoice Payment Method from the selected record.

        Uses the payment method line, its manual payment method, and journal
        record. Bank and any other method return False so the PDF stays empty.
        """
        self.ensure_one()
        method_line = self.preferred_payment_method_line_id
        if not method_line or not method_line.payment_method_id or not method_line.journal_id:
            return False
        if method_line.payment_method_id.code != 'manual':
            return False

        journal_name = (method_line.journal_id.name or '').strip().casefold()
        if journal_name == 'cash':
            return 'cash'
        if journal_name == 'credit':
            return 'credit'
        return False
