import json
import os
import threading
import uuid

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class _Log:
    def info(self, *a, **k):
        pass

    warning = info


def _ns(requests_get=None):
    src = open(os.path.join(ROOT, 'main.py'), encoding='utf-8').read()
    a = src.index('def _elegoo_cc2_serial_from_http(')
    b = src.index('def _elegoo_cc2_discover(')
    c = src.index('class ElegooCC2Connection:')
    d = src.index('_elegoo_cc2_connections = {}')
    ns = {'app_logger': _Log(), 'threading': threading, 'uuid': uuid, 'json': json, 'time': __import__('time'),
          'requests': type('R', (), {'get': staticmethod(requests_get or (lambda *a, **k: None))}),
          'mqtt': None}
    exec(src[a:b], ns)
    exec(src[c:d], ns)
    return ns


class _Msg:
    def __init__(self, topic, payload):
        self.topic = topic
        self.payload = json.dumps(payload).encode()


def _conn(ns):
    c = ns['ElegooCC2Connection'](1, '192.168.1.93', 'SN1', '123456')
    c.is_connected = True
    return c


def test_register_response_ok_string_is_accepted():
    ns = _ns()
    c = _conn(ns)
    c._on_message(None, None, _Msg(f'elegoo/SN1/{c.client_id}/register_response', {'client_id': c.client_id, 'error': 'ok'}))
    assert c.is_registered is True
    c.is_registered = False
    c._on_message(None, None, _Msg('elegoo/SN1/x/register_response', {'error': 'too many clients'}))
    assert c.is_registered is False and 'refusé' in c.last_error


def test_status_broadcast_without_register_response_marks_printer_online_and_merges_partials():
    ns = _ns()
    c = _conn(ns)
    c._on_message(None, None, _Msg('elegoo/SN1/api_status', {'method': 6000, 'result': {'extruder': {'temperature': 27, 'target': 200}, 'machine_status': {'status': 2}}}))
    c._on_message(None, None, _Msg('elegoo/SN1/api_status', {'method': 6000, 'result': {'extruder': {'temperature': 31}}}))
    assert c.is_registered is True
    snap = c.get_state_snapshot()
    assert snap['extruder'] == {'temperature': 31, 'target': 200} and snap['machine_status']['status'] == 2


def test_status_message_while_disconnected_does_not_mark_registered():
    ns = _ns()
    c = _conn(ns)
    c.is_connected = False
    c._on_message(None, None, _Msg('elegoo/SN1/api_status', {'result': {'extruder': {'temperature': 20}}}))
    assert c.is_registered is False


def test_serial_is_read_from_http_system_info():
    calls = {}

    class R:
        ok = True

        def json(self):
            return {'system_info': {'sn': 'F012ABC'}}

    def fake_get(url, params=None, timeout=None):
        calls['url'], calls['params'] = url, params
        return R()

    ns = _ns(fake_get)
    assert ns['_elegoo_cc2_serial_from_http']('192.168.1.93', '777') == 'F012ABC'
    assert calls['url'] == 'http://192.168.1.93/system/info' and calls['params'] == {'X-Token': '777'}
    ns2 = _ns(lambda *a, **k: (_ for _ in ()).throw(OSError('down')))
    assert ns2['_elegoo_cc2_serial_from_http']('1.2.3.4', '1') is None


def test_connect_failure_falls_back_to_websocket_port():
    ns = _ns()
    tried = []

    class FakeClient:
        def __init__(self, transport):
            self.transport = transport

        def connect(self, ip, port, keepalive=60):
            tried.append((self.transport, port))
            if self.transport == 'tcp':
                raise ConnectionRefusedError('closed')

        def loop_forever(self, **k):
            return None

    c = ns['ElegooCC2Connection'](1, '192.168.1.93', 'SN1', '123456')
    c._new_client = lambda transport: FakeClient(transport)
    c._heartbeat_loop = lambda: None
    c.start()
    assert tried == [('tcp', 1883), ('websockets', 9001)] and c.transport == 'websockets:9001'
