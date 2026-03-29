#!/usr/bin/env python3
"""proxy_pattern - Proxy pattern: control access to objects."""
import sys, time

class RealService:
    def __init__(self):
        self.calls = 0
    def request(self, data):
        self.calls += 1
        return f"processed:{data}"

class CachingProxy:
    def __init__(self, service):
        self._service = service
        self._cache = {}
        self.cache_hits = 0
    def request(self, data):
        if data in self._cache:
            self.cache_hits += 1
            return self._cache[data]
        result = self._service.request(data)
        self._cache[data] = result
        return result

class AccessProxy:
    def __init__(self, service, allowed_users):
        self._service = service
        self._allowed = set(allowed_users)
        self.denied = 0
    def request(self, data, user="anonymous"):
        if user not in self._allowed:
            self.denied += 1
            return None
        return self._service.request(data)

def test():
    svc = RealService()
    cp = CachingProxy(svc)
    assert cp.request("a") == "processed:a"
    assert cp.request("a") == "processed:a"
    assert svc.calls == 1
    assert cp.cache_hits == 1
    ap = AccessProxy(RealService(), ["admin"])
    assert ap.request("x", "admin") == "processed:x"
    assert ap.request("x", "guest") is None
    assert ap.denied == 1
    print("OK: proxy_pattern")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    else:
        print("Usage: proxy_pattern.py test")
