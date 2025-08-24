#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script test đơn giản cho Proxy Checker
"""

from proxy_checker import ProxyChecker

def test_single_proxy():
    """Test kiểm tra một proxy"""
    print("🧪 Test kiểm tra một proxy")
    print("=" * 40)
    
    checker = ProxyChecker(timeout=5)
    
    # Test với proxy giả (sẽ không hoạt động)
    test_proxy = "127.0.0.1:8080:test:test"
    result = checker.check_proxy(test_proxy)
    
    print(f"Proxy test: {test_proxy}")
    print(f"Kết quả: {result}")
    print()

def test_proxy_parsing():
    """Test phân tích chuỗi proxy"""
    print("🧪 Test phân tích chuỗi proxy")
    print("=" * 40)
    
    checker = ProxyChecker()
    
    test_cases = [
        "192.168.1.1:8080",
        "10.0.0.1:3128:user",
        "172.16.0.100:8080:admin:secret",
        "203.0.113.1:80"
    ]
    
    for test_case in test_cases:
        try:
            parsed = checker.parse_proxy_string(test_case)
            print(f"✓ {test_case} -> {parsed}")
        except Exception as e:
            print(f"✗ {test_case} -> Lỗi: {e}")
    
    print()

def test_invalid_proxy():
    """Test với proxy không hợp lệ"""
    print("🧪 Test với proxy không hợp lệ")
    print("=" * 40)
    
    checker = ProxyChecker(timeout=5)
    
    invalid_proxies = [
        "invalid",
        "192.168.1.1",
        "192.168.1.1:",
        ":8080",
        "192.168.1.1:8080:user:pass:extra"
    ]
    
    for invalid_proxy in invalid_proxies:
        try:
            result = checker.check_proxy(invalid_proxy)
            print(f"✓ {invalid_proxy} -> {result.get('error', 'OK')}")
        except Exception as e:
            print(f"✗ {invalid_proxy} -> Exception: {e}")
    
    print()

if __name__ == "__main__":
    print("🚀 Bắt đầu test Proxy Checker")
    print("=" * 50)
    
    test_proxy_parsing()
    test_invalid_proxy()
    test_single_proxy()
    
    print("✅ Hoàn thành test!")
    print("\n💡 Để test với proxy thật, hãy sử dụng:")
    print("python3 proxy_checker.py -p 'ip:port:user:pass'")
