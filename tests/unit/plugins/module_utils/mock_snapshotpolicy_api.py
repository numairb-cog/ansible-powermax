
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Mock Snapshot Policy Api for Snapshot Policy Test module on PowerMax"""

from __future__ import absolute_import, division, print_function

__metaclass__ = type


class MockSnapshotPolicyApi:
    SNAPSHOTPOLICY_COMMON_ARGS = {
        "state": "present",
        "snapshot_policy_name": "test_policy",
        "interval": "1 Hour",
        "secure": False,
        "snapshot_count": 10,
        "offset_mins": 0,
        "compliance_count_warning": 5,
        "compliance_count_critical": 3,
        "storage_groups": None,
        "storage_group_state": None,
        "suspend": None,
        "new_snapshot_policy_name": None
    }

    SNAPSHOTPOLICY_DETAILS = {
        "snapshot_policy_name": "test_policy",
        "snapshot_count": 10,
        "interval_mins": 60,
        "offset_mins": 0,
        "compliance_count_warning": 5,
        "compliance_count_critical": 3,
        "secure": False,
        "suspended": False,
        "storage_group_count": 0,
        "last_time_used": None
    }

    SNAPSHOTPOLICY_DETAILS_SUSPENDED = {
        "snapshot_policy_name": "test_policy",
        "snapshot_count": 10,
        "interval_mins": 60,
        "offset_mins": 0,
        "compliance_count_warning": 5,
        "compliance_count_critical": 3,
        "secure": False,
        "suspended": True,
        "storage_group_count": 0,
        "last_time_used": None
    }

    STORAGE_GROUP_DETAILS = {
        "storageGroupId": "test_sg",
        "cap_gb": 100,
        "num_of_vols": 10
    }

    @staticmethod
    def get_error_message(response_type):
        error_msg = {
            "create_policy_exception": "Create snapshot policy test_policy failed with error",
            "modify_policy_exception": "Modify snapshot policy test_policy failed with error",
            "delete_policy_exception": "Delete snapshot policy test_policy failed with error",
            "associate_sg_exception": "Associate storage group test_sg to snapshot policy test_policy failed with error",
            "disassociate_sg_exception": "Disassociate storage group test_sg from snapshot policy test_policy failed with error",
            "invalid_compliance": "The compliance count critical must be less than or equal to compliance count warning",
            "invalid_offset": "The offset_mins value cannot be greater than or equal to interval"
        }
        return error_msg.get(response_type, "")
