import unittest,tempfile,json
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace
from dnslib import DNSRecord,RCODE
from dns_server import FocusResolver

class TestDNS(unittest.TestCase):
    def test_denied(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"focus.json"
            p.write_text(json.dumps(dict(enabled=True,start=0,end=24,deny=["example.com"],allow=[])))
            result=FocusResolver(p).resolve(DNSRecord.question("www.example.com"),SimpleNamespace(protocol="udp"))
            self.assertEqual(result.header.rcode,RCODE.REFUSED)
    def test_missing_config(self):
        with tempfile.TemporaryDirectory() as d:
            result=FocusResolver(Path(d)/"missing.json").resolve(DNSRecord.question("example.com"),SimpleNamespace(protocol="udp"))
            self.assertEqual(result.header.rcode,RCODE.SERVFAIL)
