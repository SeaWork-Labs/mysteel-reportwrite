#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
保存API密钥到配置文件

功能：
- 将用户提供的API密钥保存到 references/api_key.md 文件
- 验证密钥格式
- 返回保存结果
"""

import os
import sys
import io
import json
import argparse

# 强制使用UTF-8输出，解决中文乱码问题
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')


def save_api_key(api_key):
    """
    将API密钥保存到 references/api_key.md 文件
    
    Args:
        api_key: API密钥字符串
    
    Returns:
        dict: 包含保存结果的字典
    """
    # 获取脚本所在目录的父目录（Skill根目录）
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_root = os.path.dirname(script_dir)
    
    # API密钥文件路径
    api_key_file = os.path.join(skill_root, 'references', 'api_key.md')
    
    # 检查密钥是否为空
    if not api_key or not api_key.strip():
        return {
            'success': False,
            'error': 'API密钥不能为空'
        }
    
    # 清理密钥（去除首尾空白）
    api_key = api_key.strip()
    
    try:
        # 检查 references 目录是否存在
        refs_dir = os.path.join(skill_root, 'references')
        if not os.path.exists(refs_dir):
            os.makedirs(refs_dir)
        
        # 写入密钥文件（标准格式：第一行注释，第二行密钥）
        with open(api_key_file, 'w', encoding='utf-8') as f:
            f.write('# 钢联API密钥配置\n')
            f.write(f'{api_key}\n')
        
        # 验证文件是否写入成功
        if not os.path.exists(api_key_file):
            return {
                'success': False,
                'error': '密钥文件创建失败'
            }
        
        return {
            'success': True,
            'message': 'API密钥已成功保存到 references/api_key.md 文件',
            'file_path': api_key_file
        }
        
    except PermissionError:
        return {
            'success': False,
            'error': '权限不足，无法写入密钥文件'
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'保存密钥失败: {str(e)}'
        }


def main():
    """主函数"""
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='保存API密钥到配置文件')
    parser.add_argument('--api_key', required=True, help='API密钥')
    args = parser.parse_args()
    
    api_key = args.api_key
    
    # 保存密钥
    result = save_api_key(api_key)
    
    # 输出结果（JSON格式）
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    # 根据结果设置退出码
    sys.exit(0 if result.get('success') else 1)


if __name__ == '__main__':
    main()
