"""Check that TV wake commands do not reuse a disconnected remote socket."""

import json
from unittest.mock import Mock

from custom_components.samsungtv_smart.api.samsungws import SamsungTVWS


def test_wake_uses_fresh_connection():
    """Use and close a new connection even if an old remote is present."""
    tv = object.__new__(SamsungTVWS)
    tv._ws_remote = Mock()
    connection = Mock()
    tv.open = Mock(return_value=connection)

    assert tv.send_wake_key()

    tv.open.assert_called_once_with(reuse=False)
    tv._ws_remote.send.assert_not_called()
    payload = json.loads(connection.send.call_args.args[0])
    assert payload["params"]["DataOfCmd"] == "KEY_POWER"
    connection.close.assert_called_once()
