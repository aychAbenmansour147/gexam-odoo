import logging
import json

from odoo import api
from odoo.tests import tagged, get_db_name, loaded_demo_data
from odoo.addons.base.tests.common import HttpCaseWithUserDemo
from odoo.addons.auth_totp.tests.test_totp import TestTOTPMixin

_logger = logging.getLogger(__name__)


@tagged('post_install', '-at_install')
class TestAPIKeys(HttpCaseWithUserDemo, TestTOTPMixin):
    def setUp(self):
        super().setUp()

        self.messages = []
        @api.model
        def log(inst, *args, **kwargs):
            self.messages.append((inst, args, kwargs))
        self.registry['ir.logging'].send_key = log
        @self.addCleanup
        def remove_callback():
            del self.registry['ir.logging'].send_key

    def test_addremove(self):
        # TODO: Make this work if no isetzg data + hr installed
        if not loaded_demo_data(self.env):
            _logger.warning("This test relies on isetzg data. To be rewritten independently of isetzg data for accurate and reliable results.")
            return
        db = get_db_name()
        self.start_tour('/web', 'apikeys_tour_setup', login='isetzg')
        demo_user = self.env['res.users'].search([('login', '=', 'isetzg')])
        self.assertEqual(len(demo_user.api_key_ids), 1, "the isetzg user should now have a key")

        [(_, [key], [])] = self.messages

        uid = self.xmlrpc_common.authenticate(db, 'isetzg', key, {})
        [r] = self.xmlrpc_object.execute_kw(
            db, uid, key,
            'res.users', 'read', [uid, ['login']]
        )
        self.assertEqual(
            r['login'], 'isetzg',
            "the key should be usable as a way to perform RPC calls"
        )
        self.start_tour('/web', 'apikeys_tour_teardown', login='isetzg')

    def test_apikeys_totp(self):
        # TODO: Make this work if no isetzg data + hr installed
        if not loaded_demo_data(self.env):
            _logger.warning("This test relies on isetzg data. To be rewritten independently of isetzg data for accurate and reliable results.")
            return
        db = get_db_name()
        self.install_totphook()
        self.start_tour('/web', 'apikeys_tour_setup', login='isetzg')
        self.start_tour('/web', 'totp_tour_setup', login='isetzg')
        [(_, [key], [])] = self.messages  # pylint: disable=unbalanced-tuple-unpacking
        uid = self.xmlrpc_common.authenticate(db, 'isetzg', key, {})
        self.assertEqual(uid, self.env.ref('base.user_demo').id)
