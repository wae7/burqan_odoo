from odoo import api, fields, models
from odoo.exceptions import ValidationError


DEFAULT_NOTES = """الأسعار أرض المصنع
مدة التجهيز 15-25 يوم عمل بعد تأكيد الطلب
ملاحظات الشحن: الأسعار بالدولار الأمريكي، لا يشمل الشحن الدولي أو التأمين أو الرسوم الجمركية والضرائب في بلد المقصد"""


class BurqanPriceList(models.Model):
    _name = 'burqan.price.list'
    _description = 'Customer Price List'
    _order = 'date desc, id desc'
    _rec_name = 'name'

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New',
        index=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    currency = fields.Selection(
        selection=[
            ('usd', 'USD (Dollar)'),
            ('jod', 'JOD (Jordanian Dinar)'),
        ],
        string='Currency',
        required=True,
        default='jod',
    )
    currency_symbol = fields.Char(
        string='Currency Symbol',
        compute='_compute_currency_symbol',
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True,
        index=True,
    )
    date = fields.Date(
        string='Price List Date',
        required=True,
        default=fields.Date.context_today,
    )
    validity_date = fields.Date(
        string='Validity Date',
        required=True,
    )
    line_ids = fields.One2many(
        'burqan.price.list.line',
        'price_list_id',
        string='Price List Lines',
        copy=True,
    )
    notes = fields.Text(
        string='Notes',
        default=DEFAULT_NOTES,
    )

    @api.depends('currency')
    def _compute_currency_symbol(self):
        symbols = {
            'usd': '$',
            'jod': 'د.ا',
        }
        for record in self:
            record.currency_symbol = symbols.get(record.currency, '')

    @api.constrains('date', 'validity_date')
    def _check_validity_date(self):
        for record in self:
            if record.date and record.validity_date and record.validity_date < record.date:
                raise ValidationError('Validity Date cannot be earlier than Price List Date.')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('burqan.price.list') or 'New'
        return super().create(vals_list)

    def format_report_date(self, value):
        self.ensure_one()
        return value.strftime('%d/%m/%Y') if value else ''

    def format_report_price(self, price):
        self.ensure_one()
        return '%.3f %s' % (price or 0.0, self.currency_symbol or '')

    def get_currency_label(self):
        self.ensure_one()
        return dict(self._fields['currency'].selection).get(self.currency, '')

    def get_report_note_lines(self):
        self.ensure_one()
        if not self.notes:
            return []
        return [line.strip() for line in self.notes.splitlines() if line.strip()]


class BurqanPriceListLine(models.Model):
    _name = 'burqan.price.list.line'
    _description = 'Customer Price List Line'
    _order = 'sequence, id'

    price_list_id = fields.Many2one(
        'burqan.price.list',
        string='Price List',
        required=True,
        ondelete='cascade',
        index=True,
    )
    sequence = fields.Integer(string='Sequence', default=10)
    product_id = fields.Many2one(
        'product.product',
        string='Product Name',
        required=True,
        domain=[('sale_ok', '=', True)],
    )
    origin_id = fields.Many2one(
        'res.country',
        string='Origin',
    )
    weight = fields.Char(string='Weight')
    packing = fields.Integer(string='Packing')
    price = fields.Float(
        string='Price',
        digits=(16, 3),
        required=True,
        default=0.0,
    )
    remarks = fields.Char(string='Remarks')
    barcode = fields.Char(
        related='product_id.barcode',
        string='Barcode',
        readonly=True,
        store=True,
    )
    currency = fields.Selection(
        related='price_list_id.currency',
        string='Currency',
        readonly=True,
    )
    currency_symbol = fields.Char(
        related='price_list_id.currency_symbol',
        string='Currency Symbol',
        readonly=True,
    )
