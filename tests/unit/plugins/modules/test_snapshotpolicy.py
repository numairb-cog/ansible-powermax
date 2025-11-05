
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Unit Tests for Snapshot Policy module on PowerMax"""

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
utils.PyU4V = MagicMock()
utils.PyU4V.__version__ = '10.0.0.0'
utils.pkg_resources = MagicMock()
utils.pkg_resources.parse_version = MagicMock(side_effect=lambda x: x)
from ansible.module_utils import basic
basic.AnsibleModule = MagicMock()

from ansible_collections.dellemc.powermax.plugins.modules.snapshotpolicy import SnapshotPolicy
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_snapshotpolicy_api import MockSnapshotPolicyApi
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_api_exception \
    import MockApiException
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.powermax_unit_base \
    import PowerMaxUnitBase


class TestSnapshotPolicy(PowerMaxUnitBase):
    snapshotpolicy_args = MockSnapshotPolicyApi.SNAPSHOTPOLICY_COMMON_ARGS

    @pytest.fixture
    def module_object(self):
        return SnapshotPolicy

    def test_init_check_failed(self, powermax_module_mock):
        with patch('ansible_collections.dellemc.powermax.plugins.modules.snapshotpolicy.HAS_PYU4V', False):
            with patch('ansible_collections.dellemc.powermax.plugins.modules.snapshotpolicy.PYU4V_VERSION_CHECK', "mock check err"):
                utils.get_U4V_connection = MagicMock(side_effect=MockApiException())
                powermax_module_mock.show_error_exit = MagicMock()
                powermax_module_mock.__init__()
                assert powermax_module_mock.show_error_exit.call_count == 1

    def test_create_policy_with_interval(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "interval": "1 Hour",
            "snapshot_count": 10,
            "offset_mins": 30
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            side_effect=utils.ResourceNotFoundException
        )
        powermax_module_mock.snapshot_policy.create_snapshot_policy = MagicMock(return_value=None)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.snapshot_policy.create_snapshot_policy.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_compliance_count_validation(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "interval": "1 Hour",
            "snapshot_count": 10,
            "compliance_count_warning": 3,
            "compliance_count_critical": 5
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            side_effect=utils.ResourceNotFoundException
        )
        self.capture_fail_json_method(
            MockSnapshotPolicyApi.get_error_message('invalid_compliance'),
            powermax_module_mock,
            'perform_module_operation'
        )

    def test_associate_sg_to_policy(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "storage_groups": ["test_sg"],
            "storage_group_state": "present-in-policy"
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            return_value=MockSnapshotPolicyApi.SNAPSHOTPOLICY_DETAILS
        )
        powermax_module_mock.provisioning.get_storage_group = MagicMock(
            return_value=MockSnapshotPolicyApi.STORAGE_GROUP_DETAILS
        )
        powermax_module_mock.replication.get_storagegroup_snapshot_policy_compliance = MagicMock(
            return_value={}
        )
        powermax_module_mock.snapshot_policy.associate_to_storage_groups = MagicMock(return_value=None)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.snapshot_policy.associate_to_storage_groups.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_disassociate_sg_from_policy(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "storage_groups": ["test_sg"],
            "storage_group_state": "absent-in-policy"
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            return_value=MockSnapshotPolicyApi.SNAPSHOTPOLICY_DETAILS
        )
        powermax_module_mock.provisioning.get_storage_group = MagicMock(
            return_value=MockSnapshotPolicyApi.STORAGE_GROUP_DETAILS
        )
        powermax_module_mock.replication.get_storagegroup_snapshot_policy_compliance = MagicMock(
            return_value={"snapshot_policy_name": ["test_policy"]}
        )
        powermax_module_mock.snapshot_policy.disassociate_from_storage_groups = MagicMock(return_value=None)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.snapshot_policy.disassociate_from_storage_groups.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_suspend_policy(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "suspend": True
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            return_value=MockSnapshotPolicyApi.SNAPSHOTPOLICY_DETAILS
        )
        powermax_module_mock.snapshot_policy.modify_snapshot_policy = MagicMock(return_value=None)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.snapshot_policy.modify_snapshot_policy.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_modify_policy(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "snapshot_count": 15
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            return_value=MockSnapshotPolicyApi.SNAPSHOTPOLICY_DETAILS
        )
        powermax_module_mock.snapshot_policy.modify_snapshot_policy = MagicMock(return_value=None)
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.snapshot_policy.modify_snapshot_policy.assert_called()
        assert powermax_module_mock.module.exit_json.call_args[1]['changed'] is True

    def test_create_policy_exception(self, powermax_module_mock):
        self.snapshotpolicy_args.update({
            "state": "present",
            "snapshot_policy_name": "test_policy",
            "interval": "1 Hour",
            "snapshot_count": 10
        })
        powermax_module_mock.module.params = self.snapshotpolicy_args
        powermax_module_mock.snapshot_policy.get_snapshot_policy = MagicMock(
            side_effect=utils.ResourceNotFoundException
        )
        powermax_module_mock.snapshot_policy.create_snapshot_policy = MagicMock(
            side_effect=MockApiException
        )
        self.capture_fail_json_method(
            MockSnapshotPolicyApi.get_error_message('create_policy_exception'),
            powermax_module_mock,
            'perform_module_operation'
        )
