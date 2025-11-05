
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

"""Mock SRDF Api for SRDF Test module on PowerMax"""

from __future__ import absolute_import, division, print_function

__metaclass__ = type


class MockSRDFApi:
    SRDF_COMMON_ARGS = {
        "state": "present",
        "sg_name": "test_sg",
        "remote_serial_no": "000297900330",
        "srdf_mode": "Synchronous",
        "srdf_state": None,
        "rdfg_no": None,
        "wait_for_completion": False,
        "witness": False,
        "job_id": None
    }

    SRDF_LINK_DETAILS = [{
        "storageGroupName": "test_sg",
        "rdfGroupNumber": 1,
        "remoteSymmetrix": "000297900330",
        "states": ["Synchronized"],
        "modes": ["Synchronous"],
        "largerRdfSides": ["Equal"],
        "totalTracks": 1000,
        "modified": False,
        "offline": False
    }]

    SRDF_LINK_ACTIVE = [{
        "storageGroupName": "test_sg",
        "rdfGroupNumber": 1,
        "remoteSymmetrix": "000297900330",
        "states": ["ActiveActive"],
        "modes": ["Active"],
        "largerRdfSides": ["Equal"],
        "totalTracks": 1000,
        "modified": False,
        "offline": False
    }]

    SRDF_LINK_ASYNC = [{
        "storageGroupName": "test_sg",
        "rdfGroupNumber": 2,
        "remoteSymmetrix": "000297900330",
        "states": ["Consistent"],
        "modes": ["Asynchronous"],
        "largerRdfSides": ["Equal"],
        "totalTracks": 1000,
        "modified": False,
        "offline": False
    }]

    SRDF_LINK_SUSPENDED = [{
        "storageGroupName": "test_sg",
        "rdfGroupNumber": 1,
        "remoteSymmetrix": "000297900330",
        "states": ["Suspended"],
        "modes": ["Synchronous"],
        "largerRdfSides": ["Equal"],
        "totalTracks": 1000,
        "modified": False,
        "offline": False
    }]

    SRDF_LINK_FAILED_OVER = [{
        "storageGroupName": "test_sg",
        "rdfGroupNumber": 1,
        "remoteSymmetrix": "000297900330",
        "states": ["Failed Over"],
        "modes": ["Synchronous"],
        "largerRdfSides": ["Equal"],
        "totalTracks": 1000,
        "modified": False,
        "offline": False
    }]

    RDF_GROUP_DETAILS = {
        "rdfgNumber": 1,
        "remoteRdfgNumber": 1,
        "remoteSymmetrix": "000297900330"
    }

    RDF_GROUP_LIST = [1, 2]

    @staticmethod
    def get_error_message(response_type):
        error_msg = {
            "create_srdf_exception": "Create SRDF link for storage group test_sg failed with error",
            "modify_mode_exception": "Modify SRDF mode for storage group test_sg failed with error",
            "modify_state_exception": "Modify SRDF state for storage group test_sg failed with error",
            "delete_srdf_exception": "Delete SRDF link for storage group test_sg failed with error",
            "multiple_rdfg_exception": "Multiple RDF groups found for storage group test_sg"
        }
        return error_msg.get(response_type, "")
