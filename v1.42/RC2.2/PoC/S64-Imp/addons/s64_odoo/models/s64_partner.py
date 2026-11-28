import os
from odoo import models, fields, _
from odoo.exceptions import UserError
from ..s64client import Lib, Store, S64Service, DSN_DEFAULT

HUMAN_CLASS = 1

class ResPartner(models.Model):
    _inherit = 'res.partner'

    s64_id     = fields.Char(string='S64 ID', copy=False, readonly=True, index=True)
    s64_class  = fields.Integer(string='S64 Class', readonly=True)
    s64_status = fields.Char(string='S64 Status', compute='_compute_s64_status')

    def _s64(self):
        dsn = os.environ.get('S64_DSN') or DSN_DEFAULT
        lib = Lib()
        lib.level(int(os.environ.get('S64_LOG_LEVEL', '3')))
        lf = os.environ.get('S64_LOG_FILE', '/var/lib/odoo/s64.log')
        try:
            os.makedirs(os.path.dirname(lf), exist_ok=True)
        except Exception:
            pass
        lib.logfile(lf)
        return S64Service(lib, Store(dsn))

    def _compute_s64_status(self):
        svc = None
        for rec in self:
            if not rec.s64_id:
                rec.s64_status = ''
                continue
            try:
                if svc is None:
                    svc = self._s64()
                rec.s64_status = svc.store.state_of(rec.s64_id) or ''
            except Exception:
                rec.s64_status = 'unavailable'

    def action_s64_allocate(self):
        for rec in self:
            if rec.is_company:
                raise UserError(_('S64 PoC covers Human-class persons only.'))
            if rec.s64_id:
                raise UserError(_('S64 ID already allocated: %s') % rec.s64_id)
            svc = self._s64()
            code, hx = svc.allocate(HUMAN_CLASS, 42)
            if code:
                label = ('CTRL-%d' % code) if code >= 1000 else ('E%03d' % code)
                raise UserError(_('S64 allocation failed: %s %s')
                                % (label, svc.lib.name(code)))
            rec.write({'s64_id': hx, 's64_class': HUMAN_CLASS})
        return True

    def action_s64_validate(self):
        for rec in self:
            if not rec.s64_id:
                continue
            svc = self._s64()
            code = svc.validate(rec.s64_id)
            svc.store.set_state(rec.s64_id, 'valid' if code == 0 else 'E%03d' % code)
        return True
