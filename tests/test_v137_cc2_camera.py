import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_cc2_camera_uses_port_8080_stream_and_custom_override(stellio_app):
    fn = stellio_app.view_functions['api_login'].__globals__['_resolve_printer_camera']
    d = fn({'type': 'elegoo_cc2', 'ip': '192.168.1.50', 'config': {}}, 1, 'http://x/')
    assert d['available'] is True and d['stream_url'] == 'http://192.168.1.50:8080/?action=stream'
    d2 = fn({'type': 'elegoo_cc2', 'ip': '192.168.1.50', 'config': {'camera_url': 'http://cam.local:9000/mjpeg'}}, 1, 'http://x/')
    assert d2['stream_url'] == 'http://cam.local:9000/mjpeg'
    d3 = fn({'type': 'elegoo_cc2', 'ip': '192.168.1.50', 'config': {'camera_url': 'javascript:alert(1)'}}, 1, 'http://x/')
    assert d3['stream_url'] == 'http://192.168.1.50:8080/?action=stream'
