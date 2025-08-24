#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Proxy Checker - Chương trình kiểm tra proxy còn hoạt động hay không
Hỗ trợ định dạng input: ip:port:username:pass
"""

import socket
import requests
import socks
import time
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
import sys
from typing import Dict, List, Tuple, Optional
import json

class ProxyChecker:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.test_urls = {
            'http': 'http://httpbin.org/ip',
            'https': 'https://httpbin.org/ip',
            'socks4': 'http://httpbin.org/ip',
            'socks5': 'http://httpbin.org/ip'
        }
        
    def parse_proxy_string(self, proxy_str: str) -> Dict[str, str]:
        """Phân tích chuỗi proxy dạng ip:port:username:pass"""
        parts = proxy_str.strip().split(':')
        
        if len(parts) < 2:
            raise ValueError("Định dạng proxy không hợp lệ. Cần ít nhất ip:port")
        
        proxy_info = {
            'ip': parts[0],
            'port': parts[1],
            'username': parts[2] if len(parts) > 2 else None,
            'password': parts[3] if len(parts) > 3 else None
        }
        
        return proxy_info
    
    def test_http_proxy(self, proxy_info: Dict[str, str]) -> Tuple[bool, str, float]:
        """Kiểm tra HTTP proxy"""
        try:
            proxies = {
                'http': f"http://{proxy_info['ip']}:{proxy_info['port']}",
                'https': f"http://{proxy_info['ip']}:{proxy_info['port']}"
            }
            
            if proxy_info['username'] and proxy_info['password']:
                auth = f"{proxy_info['username']}:{proxy_info['password']}@"
                proxies['http'] = f"http://{auth}{proxy_info['ip']}:{proxy_info['port']}"
                proxies['https'] = f"http://{auth}{proxy_info['ip']}:{proxy_info['port']}"
            
            start_time = time.time()
            response = requests.get(
                self.test_urls['http'],
                proxies=proxies,
                timeout=self.timeout,
                verify=False
            )
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                return True, "HTTP", response_time
            else:
                return False, "HTTP", response_time
                
        except Exception as e:
            return False, "HTTP", 0
    
    def test_https_proxy(self, proxy_info: Dict[str, str]) -> Tuple[bool, str, float]:
        """Kiểm tra HTTPS proxy"""
        try:
            proxies = {
                'http': f"https://{proxy_info['ip']}:{proxy_info['port']}",
                'https': f"https://{proxy_info['ip']}:{proxy_info['port']}"
            }
            
            if proxy_info['username'] and proxy_info['password']:
                auth = f"{proxy_info['username']}:{proxy_info['password']}@"
                proxies['http'] = f"https://{auth}{proxy_info['ip']}:{proxy_info['port']}"
                proxies['https'] = f"https://{auth}{proxy_info['ip']}:{proxy_info['port']}"
            
            start_time = time.time()
            response = requests.get(
                self.test_urls['https'],
                proxies=proxies,
                timeout=self.timeout,
                verify=False
            )
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                return True, "HTTPS", response_time
            else:
                return False, "HTTPS", response_time
                
        except Exception as e:
            return False, "HTTPS", 0
    
    def test_socks4_proxy(self, proxy_info: Dict[str, str]) -> Tuple[bool, str, float]:
        """Kiểm tra SOCKS4 proxy"""
        try:
            # Tạo socket SOCKS4
            sock = socks.socksocket()
            sock.set_proxy(
                socks.SOCKS4, 
                proxy_info['ip'], 
                int(proxy_info['port']),
                username=proxy_info['username'],
                password=proxy_info['password']
            )
            sock.settimeout(self.timeout)
            
            start_time = time.time()
            sock.connect(('httpbin.org', 80))
            response_time = time.time() - start_time
            sock.close()
            
            return True, "SOCKS4", response_time
            
        except Exception as e:
            return False, "SOCKS4", 0
    
    def test_socks5_proxy(self, proxy_info: Dict[str, str]) -> Tuple[bool, str, float]:
        """Kiểm tra SOCKS5 proxy"""
        try:
            # Tạo socket SOCKS5
            sock = socks.socksocket()
            sock.set_proxy(
                socks.SOCKS5, 
                proxy_info['ip'], 
                int(proxy_info['port']),
                username=proxy_info['username'],
                password=proxy_info['password']
            )
            sock.settimeout(self.timeout)
            
            start_time = time.time()
            sock.connect(('httpbin.org', 80))
            response_time = time.time() - start_time
            sock.close()
            
            return True, "SOCKS5", response_time
            
        except Exception as e:
            return False, "SOCKS5", 0
    
    def check_proxy(self, proxy_str: str) -> Dict[str, any]:
        """Kiểm tra proxy và trả về kết quả"""
        try:
            proxy_info = self.parse_proxy_string(proxy_str)
            
            results = {
                'proxy_string': proxy_str,
                'ip': proxy_info['ip'],
                'port': proxy_info['port'],
                'username': proxy_info['username'],
                'password': proxy_info['password'],
                'working': False,
                'proxy_type': None,
                'response_time': 0,
                'error': None
            }
            
            # Kiểm tra các loại proxy
            proxy_tests = [
                self.test_http_proxy,
                self.test_https_proxy,
                self.test_socks4_proxy,
                self.test_socks5_proxy
            ]
            
            for test_func in proxy_tests:
                try:
                    working, proxy_type, response_time = test_func(proxy_info)
                    if working:
                        results['working'] = True
                        results['proxy_type'] = proxy_type
                        results['response_time'] = round(response_time, 3)
                        break
                except Exception as e:
                    continue
            
            if not results['working']:
                results['error'] = "Proxy không hoạt động với bất kỳ giao thức nào"
            
            return results
            
        except Exception as e:
            return {
                'proxy_string': proxy_str,
                'error': f"Lỗi khi kiểm tra proxy: {str(e)}",
                'working': False
            }
    
    def check_multiple_proxies(self, proxy_list: List[str], max_workers: int = 10) -> List[Dict[str, any]]:
        """Kiểm tra nhiều proxy cùng lúc"""
        results = []
        
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            future_to_proxy = {executor.submit(self.check_proxy, proxy): proxy for proxy in proxy_list}
            
            for future in as_completed(future_to_proxy):
                result = future.result()
                results.append(result)
                print(f"✓ Đã kiểm tra: {result['proxy_string']} - {'Hoạt động' if result['working'] else 'Không hoạt động'}")
        
        return results
    
    def save_results(self, results: List[Dict[str, any]], filename: str = "proxy_results.json"):
        """Lưu kết quả vào file JSON"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            print(f"\n✓ Đã lưu kết quả vào file: {filename}")
        except Exception as e:
            print(f"✗ Lỗi khi lưu file: {e}")

def main():
    parser = argparse.ArgumentParser(description='Proxy Checker - Kiểm tra proxy còn hoạt động hay không')
    parser.add_argument('-p', '--proxy', help='Proxy string (ip:port:username:pass)')
    parser.add_argument('-f', '--file', help='File chứa danh sách proxy (mỗi dòng một proxy)')
    parser.add_argument('-t', '--timeout', type=int, default=10, help='Timeout cho mỗi request (giây)')
    parser.add_argument('-w', '--workers', type=int, default=10, help='Số luồng tối đa')
    parser.add_argument('-o', '--output', help='File output JSON')
    
    args = parser.parse_args()
    
    if not args.proxy and not args.file:
        print("Proxy Checker - Chương trình kiểm tra proxy")
        print("=" * 50)
        print("Cách sử dụng:")
        print("1. Kiểm tra một proxy: python proxy_checker.py -p 'ip:port:username:pass'")
        print("2. Kiểm tra từ file: python proxy_checker.py -f proxies.txt")
        print("3. Xem thêm tùy chọn: python proxy_checker.py -h")
        print("\nVí dụ:")
        print("python proxy_checker.py -p '192.168.1.1:8080:user:pass'")
        print("python proxy_checker.py -f proxies.txt -o results.json")
        return
    
    checker = ProxyChecker(timeout=args.timeout)
    
    if args.proxy:
        # Kiểm tra một proxy
        print(f"Đang kiểm tra proxy: {args.proxy}")
        result = checker.check_proxy(args.proxy)
        
        print("\n" + "=" * 50)
        print("KẾT QUẢ KIỂM TRA PROXY")
        print("=" * 50)
        
        if result['working']:
            print(f"✓ Proxy: {result['proxy_string']}")
            print(f"✓ Loại: {result['proxy_type']}")
            print(f"✓ Thời gian phản hồi: {result['response_time']}s")
            print(f"✓ Trạng thái: Hoạt động")
        else:
            print(f"✗ Proxy: {result['proxy_string']}")
            print(f"✗ Lỗi: {result.get('error', 'Không xác định')}")
            print(f"✗ Trạng thái: Không hoạt động")
    
    elif args.file:
        # Kiểm tra từ file
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                proxy_list = [line.strip() for line in f if line.strip()]
            
            print(f"Đang kiểm tra {len(proxy_list)} proxy từ file: {args.file}")
            print("=" * 50)
            
            results = checker.check_multiple_proxies(proxy_list, args.workers)
            
            # Thống kê
            working_count = sum(1 for r in results if r['working'])
            total_count = len(results)
            
            print("\n" + "=" * 50)
            print("THỐNG KÊ KẾT QUẢ")
            print("=" * 50)
            print(f"Tổng số proxy: {total_count}")
            print(f"Proxy hoạt động: {working_count}")
            print(f"Proxy không hoạt động: {total_count - working_count}")
            print(f"Tỷ lệ thành công: {(working_count/total_count)*100:.1f}%")
            
            # Hiển thị proxy hoạt động
            working_proxies = [r for r in results if r['working']]
            if working_proxies:
                print("\n" + "=" * 50)
                print("PROXY HOẠT ĐỘNG")
                print("=" * 50)
                for proxy in working_proxies:
                    print(f"✓ {proxy['proxy_string']} - {proxy['proxy_type']} - {proxy['response_time']}s")
            
            # Lưu kết quả
            output_file = args.output or "proxy_results.json"
            checker.save_results(results, output_file)
            
        except FileNotFoundError:
            print(f"✗ Không tìm thấy file: {args.file}")
        except Exception as e:
            print(f"✗ Lỗi khi đọc file: {e}")

if __name__ == "__main__":
    main()
