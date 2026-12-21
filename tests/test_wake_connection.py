"""Check that TV wake commands do not reuse a disconnected remote socket."""

import json
from unittest.mock import Mock, patch

from custom_components.samsungtv_smart.api.samsungws import SamsungTVWS


def test_wake_uses_fresh_connection():
    """Use and close a new connection even if an old remote is present."""
    tv = object.__new__(SamsungTVWS)
    tv._ws_remote = Mock()
    tv.connection = Mock()
    tv.timeout = 1
    tv._is_ssl_connection = Mock(return_value=False)
    tv._format_websocket_url = Mock(return_value="ws://tv.example/remote")
    tv._check_conn_id = Mock(return_value=True)
    connection = Mock()
    connection.recv.return_value = json.dumps({"event": "ms.channel.connect", "data": {}})

    with patch(
        "custom_components.samsungtv_smart.api.samsungws.websocket.create_connection",
        return_value=connection,
    ) as create_connection:
        assert tv.send_wake_key()

    create_connection.assert_called_once()
    tv.connection.send.assert_not_called()
    tv.connection.close.assert_not_called()
    tv._ws_remote.send.assert_not_called()
    payload = json.loads(connection.send.call_args.args[0])
    assert payload["params"]["DataOfCmd"] == "KEY_POWER"
    connection.close.assert_called_once()
