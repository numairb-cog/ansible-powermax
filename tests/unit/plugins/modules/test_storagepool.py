
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Unit Tests for Storage Pool module on PowerMax"""

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import pytest
from mock.mock import MagicMock, patch
from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell \
    import utils

utils.get_logger = MagicMock()
utils.has_pyu4v_sdk = MagicMock(return_value=True)
utils.pyu4v_version_check = MagicMock(return_value=None)
mock_u4v_conn = MagicMock()
utils.get_U4V_connection = MagicMock(return_value=mock_u4v_conn)
utils.close_connection = MagicMock()
from ansible.module_utils import basic
basic.AnsibleModule = MagicMock()

from ansible_collections.dellemc.powermax.plugins.modules.storagepool import Pool
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_storagepool_api import MockStoragePoolApi
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_api_exception \
    import MockApiException
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.powermax_unit_base \
    import PowerMaxUnitBase


class TestStoragePool(PowerMaxUnitBase):
    storagepool_args = MockStoragePoolApi.STORAGEPOOL_COMMON_ARGS

    @pytest.fixture
    def module_object(self):
        return Pool

    def test_init_check_failed(self, powermax_module_mock):
        with patch('ansible_collections.dellemc.powermax.plugins.modules.storagepool.HAS_PYU4V', False):
            with patch('ansible_collections.dellemc.powermax.plugins.modules.storagepool.PYU4V_VERSION_CHECK', "mock check err"):
                utils.get_U4V_connection = MagicMock(side_effect=MockApiException())
                powermax_module_mock.show_error_exit = MagicMock()
                powermax_module_mock.__init__()
                assert powermax_module_mock.show_error_exit.call_count == 3

    def test_get_pool_traditional(self, powermax_module_mock):
        self.storagepool_args.update({
            "state": "present",
            "pool": "SRP_1"
        })
        powermax_module_mock.module.params = self.storagepool_args
        powermax_module_mock.provisioning.get_srp = MagicMock(
            return_value=MockStoragePoolApi.POOL_DETAILS_TRADITIONAL
        )
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.provisioning.get_srp.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is False
        assert powermax_module_mock.module.exit_json.call_args[1]['Pool_details'] is not None

    def test_get_pool_fba(self, powermax_module_mock):
        self.storagepool_args.update({
            "state": "present",
            "pool": "SRP_2"
        })
        powermax_module_mock.module.params = self.storagepool_args
        powermax_module_mock.provisioning.get_srp = MagicMock(
            return_value=MockStoragePoolApi.POOL_DETAILS_FBA
        )
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.provisioning.get_srp.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is False
        assert powermax_module_mock.module.exit_json.call_args[1]['Pool_details'] is not None

    def test_get_pool_exception(self, powermax_module_mock):
        self.storagepool_args.update({
            "state": "present",
            "pool": "SRP_1"
        })
        powermax_module_mock.module.params = self.storagepool_args
        powermax_module_mock.provisioning.get_srp = MagicMock(
            side_effect=MockApiException
        )
        self.capture_fail_json_method(
            MockStoragePoolApi.get_error_message('get_pool_exception'),
            powermax_module_mock,
            'perform_module_operation'
        )
