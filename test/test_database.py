import unittest
import sys
import os
import tempfile
import sqlite3

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import init_db, save_evaluation, fetch_all_evaluations, fetch_evaluations, fetch_evaluation_by_id, delete_evaluation


class TestDatabase(unittest.TestCase):
    """测试数据库操作功能"""

    def setUp(self):
        """每个测试前设置临时数据库"""
        self.db_fd, self.db_path = tempfile.mkstemp()
        
        # 临时修改数据库文件路径
        import main
        self.original_db = main.DB_FILE
        main.DB_FILE = self.db_path
        
        init_db()

    def tearDown(self):
        """每个测试后清理"""
        os.close(self.db_fd)
        os.unlink(self.db_path)
        
        # 恢复原始数据库路径
        import main
        main.DB_FILE = self.original_db

    def test_init_db_creates_table(self):
        """测试数据库初始化创建表"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='evaluations'")
        result = cursor.fetchone()
        conn.close()
        
        self.assertIsNotNone(result)
        self.assertEqual(result[0], 'evaluations')

    def test_save_evaluation_without_veto(self):
        """测试保存正常评估记录"""
        company_data = {
            'company_name': '测试科技公司',
            'legal_representative': '李四',
            'phone': '13900139000',
            'email': 'lisi@test.com',
            'registration_number': '91110000987654321X',
            'province': '上海市',
            'city': '上海市',
            'district': '浦东新区',
            'registered_address': '世纪大道100号',
            'annual_report_address': 'http://test.com/report'
        }
        
        rating = ('A', '优秀', '非常优质项目', '积极争取')
        report = '测试报告内容'
        
        save_evaluation(company_data, False, None, 85.5, rating, report)
        
        evaluations = fetch_all_evaluations()
        self.assertEqual(len(evaluations), 1)
        self.assertEqual(evaluations[0]['company_name'], '测试科技公司')
        self.assertEqual(evaluations[0]['veto_triggered'], 0)

    def test_save_evaluation_with_veto(self):
        """测试保存触发一票否决的记录"""
        company_data = {
            'company_name': '禁止类公司',
            'legal_representative': '王五',
            'phone': '13700137000',
            'email': 'wangwu@test.com',
            'registration_number': '91110000111111111X',
            'province': '广东省',
            'city': '深圳市',
            'district': '南山区',
            'registered_address': '科技园路1号',
            'annual_report_address': 'http://test.com/report2'
        }
        
        save_evaluation(company_data, True, '环保红线', None, None, None)
        
        evaluations = fetch_all_evaluations()
        self.assertEqual(len(evaluations), 1)
        self.assertEqual(evaluations[0]['company_name'], '禁止类公司')
        self.assertEqual(evaluations[0]['veto_triggered'], 1)
        self.assertEqual(evaluations[0]['veto_reason'], '环保红线')

    def test_fetch_all_evaluations(self):
        """测试获取所有评估记录"""
        # 保存多条记录
        for i in range(3):
            company_data = {
                'company_name': f'公司{i+1}',
                'legal_representative': f'负责人{i+1}',
                'phone': f'1380013800{i}',
                'email': f'company{i+1}@test.com',
                'registration_number': f'9111000000000000{i}X',
                'province': '北京市',
                'city': '北京市',
                'district': '朝阳区',
                'registered_address': f'地址{i+1}',
                'annual_report_address': f'http://test{i+1}.com'
            }
            rating = ('B', '良好', '优质项目', '可以引进')
            save_evaluation(company_data, False, None, 75.0, rating, f'报告{i+1}')
        
        evaluations = fetch_all_evaluations()
        self.assertEqual(len(evaluations), 3)

    def test_fetch_evaluations_with_search(self):
        """测试搜索评估记录"""
        # 保存测试数据
        company_data1 = {
            'company_name': '阿里巴巴科技',
            'legal_representative': '张三',
            'phone': '13800138001',
            'email': 'alibaba@test.com',
            'registration_number': '91110000000000001X',
            'province': '浙江省',
            'city': '杭州市',
            'district': '滨江区',
            'registered_address': '地址1',
            'annual_report_address': 'http://test1.com'
        }
        
        company_data2 = {
            'company_name': '腾讯科技',
            'legal_representative': '李四',
            'phone': '13800138002',
            'email': 'tencent@test.com',
            'registration_number': '91110000000000002X',
            'province': '广东省',
            'city': '深圳市',
            'district': '南山区',
            'registered_address': '地址2',
            'annual_report_address': 'http://test2.com'
        }
        
        rating = ('A', '优秀', '非常优质项目', '积极争取')
        save_evaluation(company_data1, False, None, 85.0, rating, '报告1')
        save_evaluation(company_data2, False, None, 88.0, rating, '报告2')
        
        # 搜索"阿里"
        results = fetch_evaluations('阿里')
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['company_name'], '阿里巴巴科技')
        
        # 搜索"科技"
        results = fetch_evaluations('科技')
        self.assertEqual(len(results), 2)

    def test_fetch_evaluation_by_id(self):
        """测试根据ID获取评估记录"""
        company_data = {
            'company_name': '字节跳动',
            'legal_representative': '张一鸣',
            'phone': '13800138000',
            'email': 'bytedance@test.com',
            'registration_number': '91110000000000000X',
            'province': '北京市',
            'city': '北京市',
            'district': '海淀区',
            'registered_address': '中关村',
            'annual_report_address': 'http://test.com'
        }
        rating = ('A+', '卓越', '绝对优质项目', '全力争取')
        save_evaluation(company_data, False, None, 95.0, rating, '报告')
        
        evaluations = fetch_all_evaluations()
        eid = evaluations[0]['id']
        
        evaluation = fetch_evaluation_by_id(eid)
        self.assertIsNotNone(evaluation)
        self.assertEqual(evaluation['company_name'], '字节跳动')

    def test_delete_evaluation(self):
        """测试删除评估记录"""
        company_data = {
            'company_name': '待删除公司',
            'legal_representative': '测试人',
            'phone': '13800138000',
            'email': 'delete@test.com',
            'registration_number': '91110000000000000X',
            'province': '北京市',
            'city': '北京市',
            'district': '东城区',
            'registered_address': '测试地址',
            'annual_report_address': 'http://test.com'
        }
        rating = ('C', '一般', '普通项目', '谨慎引进')
        save_evaluation(company_data, False, None, 65.0, rating, '报告')
        
        evaluations = fetch_all_evaluations()
        self.assertEqual(len(evaluations), 1)
        
        eid = evaluations[0]['id']
        delete_evaluation(eid)
        
        evaluations_after = fetch_all_evaluations()
        self.assertEqual(len(evaluations_after), 0)

    def test_database_field_completeness(self):
        """测试数据库字段完整性"""
        company_data = {
            'company_name': '完整字段测试公司',
            'legal_representative': '测试负责人',
            'phone': '13800138888',
            'email': 'complete@test.com',
            'registration_number': '91110000123456789X',
            'province': '江苏省',
            'city': '南京市',
            'district': '玄武区',
            'registered_address': '完整地址',
            'annual_report_address': 'http://complete.com'
        }
        rating = ('B', '良好', '优质项目', '可以引进')
        report = '完整测试报告'
        
        save_evaluation(company_data, False, None, 78.5, rating, report)
        
        evaluations = fetch_all_evaluations()
        evaluation = fetch_evaluation_by_id(evaluations[0]['id'])
        
        # 验证所有字段都被正确保存
        self.assertEqual(evaluation['company_name'], '完整字段测试公司')
        self.assertEqual(evaluation['legal_representative'], '测试负责人')
        self.assertEqual(evaluation['phone'], '13800138888')
        self.assertEqual(evaluation['email'], 'complete@test.com')
        self.assertEqual(evaluation['registration_number'], '91110000123456789X')
        self.assertEqual(evaluation['province'], '江苏省')
        self.assertEqual(evaluation['city'], '南京市')
        self.assertEqual(evaluation['district'], '玄武区')
        self.assertIsNotNone(evaluation['created_at'])


if __name__ == '__main__':
    unittest.main()
