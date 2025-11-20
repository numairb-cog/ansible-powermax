# Copyright: (c) 2022-2025, Dell Technologies

# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import pytest
from mock.mock import MagicMock, patch
from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell \
    import utils


utils.get_logger = MagicMock()
utils.has_pyu4v_sdk = MagicMock(return_value=True)
utils.pyu4v_version_check = MagicMock(return_value=None)
utils.get_U4V_connection = MagicMock()
utils.close_connection = MagicMock()
from ansible.module_utils import basic
basic.AnsibleModule = MagicMock()

from ansible_collections.dellemc.powermax.plugins.modules.portgroup import PortGroup
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_portgroup_api import MockPortGroupApi
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.mock_api_exception \
    import MockApiException
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.powermax_unit_base \
    import PowerMaxUnitBase
from ansible_collections.dellemc.powermax.tests.unit.plugins.module_utils.shared_library.fail_json \
    import FailJsonException


class TestPortGroup(PowerMaxUnitBase):
    port_group_args = MockPortGroupApi.PORT_GROUP_COMMON_ARGS

    @pytest.fixture
    def module_object(self):
        return PortGroup

    @pytest.fixture
    def port_group_response(self):
        return MockPortGroupApi.PORT_GROUP_RESPONSE

    def test_portgroup_init_check_failed(self, powermax_module_mock):
        with patch('ansible_collections.dellemc.powermax.plugins.modules.portgroup.HAS_PYU4V', False):
            with patch('ansible_collections.dellemc.powermax.plugins.modules.portgroup.PYU4V_VERSION_CHECK', "mock check err"):
                utils.get_U4V_connection = MagicMock(side_effect=MockApiException())
                powermax_module_mock.show_error_exit = MagicMock()
                powermax_module_mock.__init__()
                assert powermax_module_mock.show_error_exit.call_count == 3

    def test_get_port_group(self, powermax_module_mock):
        powermax_module_mock.module.params = self.port_group_args
        powermax_module_mock.perform_module_operation()
        powermax_module_mock.provisioning.get_port_group.assert_called()

    class TestCreate:
        def test_create_port_group_invalid_port_state(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args
            powermax_module_mock.module.params.update({"ports": [{"director_id": "FA-1D", "port_id": "5"}],
                                                       "port_group_protocol": "iSCSI",
                                                       "port_state": "absent-in-group"})
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value={})
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            assert MockPortGroupApi.get_error_message('invalid_port_state') in str(exc_info.value)

        @pytest.mark.parametrize("ports,is_v4,check_mode,expected_method", [
            ([], True, False, "create_empty_port_group"),
            ([{"director_id": "FA-1D", "port_id": "5"}], True, False, "create_new_port_group"),
            ([], True, True, None),
            ([], False, False, "create_multiport_port_group"),
        ])
        def test_create_port_group_scenarios(self, powermax_module_mock, ports, is_v4, check_mode, expected_method):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            if ports:
                powermax_module_mock.module.params.update({
                    "ports": ports,
                    "port_group_protocol": "iSCSI",
                    "port_state": "present-in-group"
                })
            powermax_module_mock.module.check_mode = check_mode
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value={})
            utils.is_array_v4 = MagicMock(return_value=is_v4)
            
            powermax_module_mock.perform_module_operation()
            
            if expected_method:
                method = getattr(powermax_module_mock.provisioning, expected_method)
                if check_mode:
                    method.assert_not_called()
                else:
                    method.assert_called()
            else:
                powermax_module_mock.provisioning.create_empty_port_group.assert_not_called()

        def test_create_port_group_exception(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args
            powermax_module_mock.module.params.update({"ports": [{"director_id": "FA-1D", "port_id": "5"}],
                                                       "port_group_protocol": "iSCSI",
                                                       "port_state": "present-in-group"})
            powermax_module_mock.provisioning.get_port_group = MagicMock(side_effect=MockApiException)
            powermax_module_mock.provisioning.create_new_port_group = MagicMock(side_effect=MockApiException)
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            
            error_msg = MockPortGroupApi.get_error_message('create_portgroup_exception', portgroup_name="test_portgroup")
            assert error_msg in str(exc_info.value)

    class TestAddPort:
        @pytest.mark.parametrize("port,check_mode,should_modify", [
            ({"director_id": "FA-1D", "port_id": "10"}, False, True),
            ({"director_id": "FA-1D", "port_id": "10"}, True, False),
            ({"director_id": "FA-2D", "port_id": "5"}, False, False),
        ])
        def test_add_port_to_port_group(self, powermax_module_mock, port_group_response, port, check_mode, should_modify):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [port],
                "port_group_protocol": "iSCSI",
                "port_state": "present-in-group"
            })
            powermax_module_mock.module.check_mode = check_mode
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            
            powermax_module_mock.perform_module_operation()
            
            if should_modify:
                powermax_module_mock.provisioning.modify_port_group.assert_called()
            else:
                powermax_module_mock.provisioning.modify_port_group.assert_not_called()

        def test_add_port_to_empty_port_group(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [{"director_id": "FA-1D", "port_id": "10"}],
                "port_group_protocol": "iSCSI",
                "port_state": "present-in-group"
            })
            empty_portgroup_response = MockPortGroupApi.PORT_GROUP_RESPONSE.copy()
            empty_portgroup_response.pop("symmetrixPortKey", None)
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=empty_portgroup_response)
            
            powermax_module_mock.perform_module_operation()
            
            powermax_module_mock.provisioning.modify_port_group.assert_called()

        def test_add_port_to_port_group_exception(self, powermax_module_mock, port_group_response):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [{"director_id": "FA-1D", "port_id": "10"}],
                "port_group_protocol": "iSCSI",
                "port_state": "present-in-group"
            })
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            powermax_module_mock.provisioning.modify_port_group = MagicMock(side_effect=MockApiException)
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            
            error_msg = MockPortGroupApi.get_error_message('add_port_exception', portgroup_name="test_portgroup")
            assert error_msg in str(exc_info.value)

    class TestRemovePort:
        @pytest.mark.parametrize("port,check_mode,should_modify", [
            ({"director_id": "FA-2D", "port_id": "5"}, False, True),
            ({"director_id": "FA-2D", "port_id": "5"}, True, False),
            ({"director_id": "FA-2D", "port_id": "10"}, False, False),
        ])
        def test_remove_port_from_port_group(self, powermax_module_mock, port_group_response, port, check_mode, should_modify):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [port],
                "port_group_protocol": "iSCSI",
                "port_state": "absent-in-group"
            })
            powermax_module_mock.module.check_mode = check_mode
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            
            powermax_module_mock.perform_module_operation()
            
            if should_modify:
                powermax_module_mock.provisioning.modify_port_group.assert_called()
            else:
                powermax_module_mock.provisioning.modify_port_group.assert_not_called()

        def test_remove_port_from_empty_port_group(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [{"director_id": "FA-2D", "port_id": "5"}],
                "port_group_protocol": "iSCSI",
                "port_state": "absent-in-group"
            })
            empty_portgroup_response = MockPortGroupApi.PORT_GROUP_RESPONSE.copy()
            empty_portgroup_response.pop("symmetrixPortKey", None)
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=empty_portgroup_response)
            
            powermax_module_mock.perform_module_operation()
            
            powermax_module_mock.provisioning.modify_port_group.assert_not_called()

        def test_remove_port_from_port_group_exception(self, powermax_module_mock, port_group_response):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({
                "ports": [{"director_id": "FA-2D", "port_id": "5"}],
                "port_group_protocol": "iSCSI",
                "port_state": "absent-in-group"
            })
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            powermax_module_mock.provisioning.modify_port_group = MagicMock(side_effect=MockApiException)
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            
            error_msg = MockPortGroupApi.get_error_message('remove_port_exception', portgroup_name="test_portgroup")
            assert error_msg in str(exc_info.value)

    class TestRename:
        @pytest.mark.parametrize("new_name,check_mode,should_modify", [
            ("test_portgroup_new", False, True),
            ("test_portgroup_new", True, False),
            ("test_portgroup", False, False),
        ])
        def test_rename_port_group(self, powermax_module_mock, port_group_response, new_name, check_mode, should_modify):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({"new_name": new_name})
            powermax_module_mock.module.check_mode = check_mode
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            
            powermax_module_mock.perform_module_operation()
            
            if should_modify:
                powermax_module_mock.provisioning.modify_port_group.assert_called()
            else:
                powermax_module_mock.provisioning.modify_port_group.assert_not_called()

        def test_rename_port_group_empty_name(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({"new_name": ""})
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.modify_portgroup("test_portgroup")
            
            assert "test_portgroup" in str(exc_info.value)

        def test_rename_port_group_exception(self, powermax_module_mock):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({"new_name": "test_portgroup_new"})
            powermax_module_mock.provisioning.modify_port_group = MagicMock(side_effect=MockApiException)
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            
            error_msg = MockPortGroupApi.get_error_message('rename_portgroup_exception', portgroup_name="test_portgroup")
            assert error_msg in str(exc_info.value)

    class TestDelete:
        @pytest.mark.parametrize("check_mode,should_delete", [
            (False, True),
            (True, False),
        ])
        def test_delete_port_group(self, powermax_module_mock, port_group_response, check_mode, should_delete):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({"state": "absent"})
            powermax_module_mock.module.check_mode = check_mode
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            powermax_module_mock.provisioning.delete_port_group = MagicMock()
            
            powermax_module_mock.perform_module_operation()
            
            if should_delete:
                powermax_module_mock.provisioning.delete_port_group.assert_called()
            else:
                powermax_module_mock.provisioning.delete_port_group.assert_not_called()

        def test_delete_port_group_exception(self, powermax_module_mock, port_group_response):
            powermax_module_mock.module.params = TestPortGroup.port_group_args.copy()
            powermax_module_mock.module.params.update({"state": "absent"})
            powermax_module_mock.provisioning.get_port_group = MagicMock(return_value=port_group_response)
            powermax_module_mock.provisioning.delete_port_group = MagicMock(side_effect=MockApiException)
            
            with pytest.raises(FailJsonException) as exc_info:
                powermax_module_mock.perform_module_operation()
            
            error_msg = MockPortGroupApi.get_error_message('delete_portgroup_exception', portgroup_name="test_portgroup")
            assert error_msg in str(exc_info.value)

    def test_show_error_exception(self, powermax_module_mock):
        msg = "Error message"
        utils.close_connection = MagicMock(side_effect=MockApiException)
        
        with pytest.raises(FailJsonException) as exc_info:
            powermax_module_mock.show_error_exit(msg)
        
        assert msg in str(exc_info.value)
