#!/bin/bash

echo "🚀 Đang cài đặt Proxy Checker..."
echo "=================================="

# Kiểm tra Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 không được cài đặt. Vui lòng cài đặt Python3 trước."
    exit 1
fi

echo "✅ Python3 đã được cài đặt"

# Cài đặt dependencies
echo "📦 Đang cài đặt các thư viện cần thiết..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Cài đặt thành công!"
    echo ""
    echo "🎯 Cách sử dụng:"
    echo "1. Kiểm tra một proxy: python3 proxy_checker.py -p 'ip:port:user:pass'"
    echo "2. Kiểm tra từ file: python3 proxy_checker.py -f proxies.txt"
    echo "3. Xem trợ giúp: python3 proxy_checker.py -h"
    echo ""
    echo "📖 Đọc README.md để biết thêm chi tiết"
else
    echo "❌ Có lỗi xảy ra khi cài đặt. Vui lòng kiểm tra lại."
    exit 1
fi
