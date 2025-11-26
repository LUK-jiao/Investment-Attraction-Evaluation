#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试运行脚本
运行所有测试或指定的测试模块
"""
import unittest
import sys
import os

# 添加父目录到路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


def run_all_tests():
    """运行所有测试"""
    loader = unittest.TestLoader()
    start_dir = os.path.dirname(__file__)
    suite = loader.discover(start_dir, pattern='test_*.py')
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


def run_specific_test(test_module):
    """运行指定的测试模块"""
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromName(test_module)
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    print("=" * 70)
    print("招商引资项目评估系统 - 测试套件")
    print("=" * 70)
    
    if len(sys.argv) > 1:
        # 运行指定的测试模块
        test_module = sys.argv[1]
        print(f"\n运行测试模块: {test_module}\n")
        success = run_specific_test(test_module)
    else:
        # 运行所有测试
        print("\n运行所有测试...\n")
        success = run_all_tests()
    
    print("\n" + "=" * 70)
    if success:
        print("✓ 所有测试通过!")
        sys.exit(0)
    else:
        print("✗ 部分测试失败")
        sys.exit(1)
