"""Opt-in loopback DNS prototype. No automatic network settings changes."""
import argparse
import json
from datetime import datetime
from pathlib import Path
from dnslib import RCODE, DNSRecord
from dnslib.server import BaseResolver, DNSServer
from policy import blocked,in_session

class FocusResolver(BaseResolver):
    def __init__(self,config,upstream="1.1.1.1",port=53):
        self.config=Path(config)
        self.upstream=upstream
        self.port=port

    def resolve(self,request,handler):
        reply=request.reply()
        try:
            cfg=json.loads(self.config.read_text())
            active=cfg.get("enabled",False) and in_session(datetime.now().hour,cfg["start"],cfg["end"])
            if blocked(str(request.q.qname),cfg["deny"],cfg.get("allow",[]),active):
                reply.header.rcode=RCODE.REFUSED
                return reply
            raw=request.send(self.upstream,self.port,tcp=(handler.protocol=="tcp"),timeout=3)
            upstream=DNSRecord.parse(raw)
            if upstream.header.tc and handler.protocol!="tcp":
                # Return truncated response; client can retry over TCP.
                return upstream
            return upstream
        except Exception:
            reply.header.rcode=RCODE.SERVFAIL
            return reply

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--config",default="focus.json")
    p.add_argument("--port",type=int,default=5353)
    p.add_argument("--upstream",default="1.1.1.1")
    args=p.parse_args()
    resolver=FocusResolver(args.config,args.upstream)
    from dnslib.server import DNSLogger
    logger=DNSLogger(log="-request,-reply,-truncated,-error,-data,-recv,-send")
    udp=DNSServer(resolver,address="127.0.0.1",port=args.port,logger=logger)
    tcp=DNSServer(resolver,address="127.0.0.1",port=args.port,tcp=True,logger=logger)
    udp.start_thread()
    tcp.start()

if __name__=="__main__": main()
