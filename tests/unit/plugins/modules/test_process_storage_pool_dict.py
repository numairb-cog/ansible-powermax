
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Unit Tests for Process Storage Pool Dict module on PowerMax"""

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

from ansible_collections.dellemc.powermax.plugins.modules.process_storage_pool_dict import ProcessPoolDict
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_process_storage_pool_dict_api \
    import MockProcessStoragePoolDictApi
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_api_exception \
    import MockApiException
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.powermax_unit_base \
    import PowerMaxUnitBase


class TestProcessStoragePoolDict(PowerMaxUnitBase):
    process_dict_args = MockProcessStoragePoolDictApi.PROCESS_DICT_COMMON_ARGS

    @pytest.fixture
    def module_object(self):
        return ProcessPoolDict

    def test_init(self, powermax_module_mock):
        self.process_dict_args.update({
            "pool_data": MockProcessStoragePoolDictApi.POOL_DATA_LIST,
            "size": 50,
            "service_level": "Diamond"
        })
        powermax_module_mock.module.params = self.process_dict_args
        powermax_module_mock.perform_module_operation()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is False

    def test_process_data_best_fit(self, powermax_module_mock):
        self.process_dict_args.update({
            "pool_data": MockProcessStoragePoolDictApi.POOL_DATA_LIST,
            "size": 50,
            "service_level": "Diamond"
        })
        powermax_module_mock.module.params = self.process_dict_args
        powermax_module_mock.perform_module_operation()
        result = powermax_module_mock.module.exit_json.call_args[1]
        assert result['changed'] is False
        assert 'Pool_details' in result

    def test_process_data_service_level_filter(self, powermax_module_mock):
        self.process_dict_args.update({
            "pool_data": MockProcessStoragePoolDictApi.POOL_DATA_LIST,
            "size": 50,
            "service_level": "Platinum"
        })
        powermax_module_mock.module.params = self.process_dict_args
        powermax_module_mock.perform_module_operation()
        result = powermax_module_mock.module.exit_json.call_args[1]
        assert result['changed'] is False

    def test_process_data_no_suitable_pool(self, powermax_module_mock):
        self.process_dict_args.update({
            "pool_data": MockProcessStoragePoolDictApi.POOL_DATA_SMALL,
            "size": 5000,
            "service_level": "Diamond"
        })
        powermax_module_mock.module.params = self.process_dict_args
        self.capture_fail_json_method(
            MockProcessStoragePoolDictApi.get_error_message('no_suitable_pool'),
            powermax_module_mock,
            'perform_module_operation'
        )

    def test_sort_capacity(self, powermax_module_mock):
        self.process_dict_args.update({
            "pool_data": MockProcessStoragePoolDictApi.POOL_DATA_LIST,
            "size": 50,
            "service_level": "Diamond"
        })
        powermax_module_mock.module.params = self.process_dict_args
        powermax_module_mock.perform_module_operation()
        result = powermax_module_mock.module.exit_json.call_args[1]
        assert result['changed'] is False
        assert 'Pool_details' in result
