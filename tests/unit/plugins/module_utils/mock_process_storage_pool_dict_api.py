
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Mock Process Storage Pool Dict Api for Test module on PowerMax"""

from __future__ import absolute_import, division, print_function

__metaclass__ = type


class MockProcessStoragePoolDictApi:
    PROCESS_DICT_COMMON_ARGS = {
        "pool_data": [],
        "size": 50,
        "service_level": "Diamond",
        "sg_name": None
    }

    POOL_DATA_LIST = [
        {
            "serial_no": "000297900330",
            "srpId": "SRP_1",
            "service_levels": ["Diamond", "Platinum", "Gold"],
            "total_free_tb": 100.5,
            "srp_capacity": {
                "effective_used_capacity_percent": 30
            }
        },
        {
            "serial_no": "000297900330",
            "srpId": "SRP_2",
            "service_levels": ["Diamond", "Platinum"],
            "total_free_tb": 75.2,
            "srp_capacity": {
                "effective_used_capacity_percent": 50
            }
        },
        {
            "serial_no": "000297900330",
            "srpId": "SRP_3",
            "service_levels": ["Platinum", "Gold"],
            "total_free_tb": 150.8,
            "fba_srp_capacity": {
                "effective": {
                    "effective_used_percent": 20
                }
            }
        }
    ]

    POOL_DATA_SMALL = [
        {
            "serial_no": "000297900330",
            "srpId": "SRP_1",
            "service_levels": ["Diamond"],
            "total_free_tb": 0.01,
            "srp_capacity": {
                "effective_used_capacity_percent": 99
            }
        }
    ]

    STORAGE_GROUP_DETAILS = {
        "storageGroupId": "test_sg",
        "cap_gb": 30,
        "srpId": "SRP_1"
    }

    @staticmethod
    def get_error_message(response_type):
        error_msg = {
            "size_zero": "Size can not be 0 (Zero)",
            "invalid_sg_name": "Please provide valid storage group name.",
            "no_suitable_pool": "NOT_FOUND",
            "insufficient_space": "The requested size is not available on the array.",
            "sg_multiple_arrays": "Storage group test_sg exists on multiple arrays"
        }
        return error_msg.get(response_type, "")
