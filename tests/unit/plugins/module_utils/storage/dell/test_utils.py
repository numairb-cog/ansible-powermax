
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Unit Tests for utils module"""

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import pytest


class TestUtils:

    def test_get_size_bytes_kb(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 100
        cap_units = 'KB'
        result = utils.get_size_bytes(size, cap_units)
        assert result == 100 * 1024

    def test_get_size_bytes_mb(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 100
        cap_units = 'MB'
        result = utils.get_size_bytes(size, cap_units)
        assert result == 100 * 1024 * 1024

    def test_get_size_bytes_gb(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 50
        cap_units = 'GB'
        result = utils.get_size_bytes(size, cap_units)
        assert result == 50 * 1024 * 1024 * 1024

    def test_get_size_bytes_tb(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 2
        cap_units = 'TB'
        result = utils.get_size_bytes(size, cap_units)
        assert result == 2 * 1024 * 1024 * 1024 * 1024

    def test_get_size_bytes_cyl(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 10
        cap_units = 'CYL'
        result = utils.get_size_bytes(size, cap_units)
        assert result == 10 * 1920 * 1024

    def test_get_size_in_gb(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        size = 2048
        cap_units = 'MB'
        result = utils.get_size_in_gb(size, cap_units)
        assert result == 2.0

    def test_is_valid_initiator_fc(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        fc_initiator = '1000000000000001'
        result = utils.is_valid_initiator(fc_initiator)
        assert result is True

    def test_is_valid_initiator_iscsi_iqn(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        iscsi_initiator = 'iqn.1991-05.com.example:host1'
        result = utils.is_valid_initiator(iscsi_initiator)
        assert result is True

    def test_is_valid_initiator_iscsi_eui(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        iscsi_initiator = 'eui.0123456789abcdef'
        result = utils.is_valid_initiator(iscsi_initiator)
        assert result is True

    def test_is_valid_initiator_invalid(self):
        from ansible_collections.dellemc.powermax.plugins.module_utils.storage.dell import utils
        invalid_initiator = 'invalid_format'
        result = utils.is_valid_initiator(invalid_initiator)
        assert result is False
