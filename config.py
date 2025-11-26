"""
数据库配置文件
请根据实际情况修改数据库连接参数
"""

# MySQL数据库配置
DB_CONFIG = {
    'host': 'your-mysql-host.com',  # 数据库主机地址，如：localhost 或远程IP
    'port': 3306,                    # MySQL默认端口
    'user': 'your_username',         # 数据库用户名
    'password': 'your_password',     # 数据库密码
    'database': 'investment_eval',   # 数据库名称
    'charset': 'utf8mb4',           # 字符集
    'autocommit': True              # 自动提交
}

# 连接池配置（可选）
POOL_CONFIG = {
    'pool_name': 'investment_pool',
    'pool_size': 5,                 # 连接池大小
    'pool_reset_session': True
}
