
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Unit Tests for SRDF module on PowerMax"""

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

from ansible_collections.dellemc.powermax.plugins.modules.srdf import SRDF
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_srdf_api import MockSRDFApi
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_api_exception \
    import MockApiException
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.powermax_unit_base \
    import PowerMaxUnitBase


class TestSRDF(PowerMaxUnitBase):
    srdf_args = MockSRDFApi.SRDF_COMMON_ARGS

    @pytest.fixture
    def module_object(self):
        return SRDF

    def test_init_check_failed(self, powermax_module_mock):
        with patch('ansible_collections.dellemc.powermax.plugins.modules.srdf.HAS_PYU4V', False):
            with patch('ansible_collections.dellemc.powermax.plugins.modules.srdf.PYU4V_VERSION_CHECK', "mock check err"):
                utils.get_U4V_connection = MagicMock(side_effect=MockApiException())
                powermax_module_mock.show_error_exit = MagicMock()
                powermax_module_mock.__init__()
                assert powermax_module_mock.show_error_exit.call_count == 3

    def test_create_srdf_link_active(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "remote_serial_no": "000297900330",
            "srdf_mode": "Active",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(return_value=None)
        powermax_module_mock.replication.create_storage_group_srdf_pairings = MagicMock(return_value={"success": True})
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.replication.create_storage_group_srdf_pairings.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_create_srdf_link_async(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "remote_serial_no": "000297900330",
            "srdf_mode": "Asynchronous",
            "rdfg_no": 2
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(return_value=None)
        powermax_module_mock.replication.create_storage_group_srdf_pairings = MagicMock(return_value={"success": True})
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.replication.create_storage_group_srdf_pairings.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_modify_srdf_state_establish(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "srdf_state": "Establish",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(
            return_value=MockSRDFApi.SRDF_LINK_SUSPENDED[0]
        )
        powermax_module_mock.replication.modify_storage_group_srdf = MagicMock(return_value=None)
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.replication.modify_storage_group_srdf.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_modify_srdf_state_suspend(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "srdf_state": "Suspend",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(
            return_value=MockSRDFApi.SRDF_LINK_DETAILS[0]
        )
        powermax_module_mock.replication.modify_storage_group_srdf = MagicMock(return_value=None)
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.replication.modify_storage_group_srdf.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_modify_srdf_state_failover(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "srdf_state": "Failover",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(
            return_value=MockSRDFApi.SRDF_LINK_DETAILS[0]
        )
        powermax_module_mock.replication.modify_storage_group_srdf = MagicMock(return_value=None)
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.replication.modify_storage_group_srdf.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_srdf_link_idempotency(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "srdf_state": "Establish",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(
            return_value=MockSRDFApi.SRDF_LINK_DETAILS[0]
        )
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        powermax_module_mock.perform_module_operation()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is False

    def test_create_srdf_link_exception(self, powermax_module_mock):
        self.srdf_args.update({
            "state": "present",
            "sg_name": "test_sg",
            "remote_serial_no": "000297900330",
            "srdf_mode": "Synchronous",
            "rdfg_no": 1
        })
        powermax_module_mock.module.params = self.srdf_args
        powermax_module_mock.replication.get_storage_group_srdf_details = MagicMock(return_value=None)
        powermax_module_mock.replication.create_storage_group_srdf_pairings = MagicMock(
            side_effect=MockApiException
        )
        powermax_module_mock.replication.get_rdf_group = MagicMock(return_value=MockSRDFApi.RDF_GROUP_DETAILS)
        self.capture_fail_json_method(
            MockSRDFApi.get_error_message('create_srdf_exception'),
            powermax_module_mock,
            'perform_module_operation'
        )
