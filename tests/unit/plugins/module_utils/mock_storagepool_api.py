
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Mock Storage Pool Api for Storage Pool Test module on PowerMax"""

from __future__ import absolute_import, division, print_function

__metaclass__ = type


class MockStoragePoolApi:
    STORAGEPOOL_COMMON_ARGS = {
        "state": "present",
        "pool": "SRP_1"
    }

    POOL_DETAILS_TRADITIONAL = {
        "srpId": "SRP_1",
        "serial_no": "000297900330",
        "service_levels": ["Diamond", "Platinum", "Gold"],
        "srp_capacity": {
            "usable_total_tb": 100.5,
            "usable_used_tb": 50.2,
            "effective_used_capacity_percent": 50
        },
        "total_free_tb": 50.3
    }

    POOL_DETAILS_FBA = {
        "srpId": "SRP_2",
        "serial_no": "000297900330",
        "service_levels": ["Diamond", "Platinum"],
        "fba_srp_capacity": {
            "effective": {
                "free_tb": 75.5,
                "used_tb": 24.5,
                "effective_used_percent": 25
            }
        },
        "total_free_tb": 75.5
    }

    @staticmethod
    def get_error_message(response_type):
        error_msg = {
            "get_pool_exception": "Failed to get details of storage pool SRP_1 with error",
            "pool_not_found": "Storage pool SRP_1 not found - Creation of storage pool is not allowed",
            "delete_not_allowed": "Deletion of storage pool is not allowed through Ansible module",
            "invalid_pool": "Please provide valid storage pool."
        }
        return error_msg.get(response_type, "")
