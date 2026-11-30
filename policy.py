import sys

def blocked(domain, deny, allow=(), active=True):
    def matches(rule):
        host = domain.strip().lower().rstrip('.')
        rule = rule.strip().lower().rstrip('.')
        return bool(rule) and (host == rule or host.endswith('.' + rule))
    return active and not any(map(matches, allow)) and any(map(matches, deny))

def in_session(hour, start, end):
    return start <= hour < end if start <= end else hour >= start or hour < end

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python policy.py DOMAIN')
    print('BLOCK' if blocked(sys.argv[1], ['reddit.com', 'youtube.com']) else 'ALLOW')
