import unittest
import sys
import os
import tempfile
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import app, init_db


class TestFlaskApp(unittest.TestCase):
    """测试Flask应用的路由和功能"""

    def setUp(self):
        """每个测试前设置"""
        self.db_fd, self.db_path = tempfile.mkstemp()
        app.config['TESTING'] = True
        app.config['DATABASE'] = self.db_path
        
        # 临时修改数据库文件路径
        import main
        self.original_db = main.DB_FILE
        main.DB_FILE = self.db_path
        
        self.client = app.test_client()
        
        with app.app_context():
            init_db()

    def tearDown(self):
        """每个测试后清理"""
        os.close(self.db_fd)
        os.unlink(self.db_path)
        
        # 恢复原始数据库路径
        import main
        main.DB_FILE = self.original_db

    def test_index_route(self):
        """测试首页路由"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)

    def test_company_info_get(self):
        """测试企业信息页面GET请求"""
        response = self.client.get('/company_info')
        self.assertEqual(response.status_code, 200)

    def test_company_info_post(self):
        """测试企业信息页面POST请求"""
        data = {
            'company_name': '测试科技有限公司',
            'legal_representative': '张三',
            'phone': '13800138000',
            'email': 'test@example.com',
            'registration_number': '91110000123456789X',
            'province': '北京市',
            'city': '北京市',
            'district': '海淀区',
            'registered_address': '中关村大街1号',
            'annual_report_address': 'http://example.com/report'
        }
        
        response = self.client.post('/company_info', data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)  # 重定向
        self.assertIn('/veto_check', response.location)

    def test_veto_check_get(self):
        """测试一票否决检查页面GET请求"""
        with self.client.session_transaction() as sess:
            sess['company_data'] = {'company_name': '测试公司'}
        
        response = self.client.get('/veto_check')
        self.assertEqual(response.status_code, 200)

    def test_veto_check_post_no_veto(self):
        """测试一票否决检查 - 未触发否决"""
        with self.client.session_transaction() as sess:
            sess['company_data'] = {'company_name': '测试公司'}
        
        data = {
            'veto_1': '2',  # 否
            'veto_2': '2',
            'veto_3': '2',
            'veto_4': '2'
        }
        
        response = self.client.post('/veto_check', data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/indicators', response.location)

    def test_veto_check_post_with_veto(self):
        """测试一票否决检查 - 触发否决"""
        with self.client.session_transaction() as sess:
            sess['company_data'] = {'company_name': '测试公司'}
        
        data = {
            'veto_1': '1',  # 是 - 触发否决
            'veto_2': '2',
            'veto_3': '2',
            'veto_4': '2'
        }
        
        response = self.client.post('/veto_check', data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/result', response.location)

    def test_indicators_get(self):
        """测试指标评估页面GET请求"""
        response = self.client.get('/indicators')
        self.assertEqual(response.status_code, 200)

    def test_indicators_post_full_evaluation(self):
        """测试完整的指标评估POST请求"""
        with self.client.session_transaction() as sess:
            sess['company_data'] = {'company_name': '测试公司'}
        
        # 构造完整的指标数据
        data = {
            'A1': '1', 'A2': '1', 'A3': '1',
            'B1': '1', 'B2': '1', 'B3': '1', 'B4': '1',
            'C1': '1', 'C2': '1', 'C3': '1', 'C4': '1', 'C5': '1',
            'D1': '1', 'D2': '1', 'D3': '1',
            'E1': '1', 'E2': '1', 'E3': '1', 'E4': '1'
        }
        
        response = self.client.post('/indicators', data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)
        self.assertIn('/result', response.location)

    def test_indicators_post_with_c1_percent(self):
        """测试C1指标低于标准的情况"""
        with self.client.session_transaction() as sess:
            sess['company_data'] = {'company_name': '测试公司'}
        
        data = {
            'A1': '1', 'A2': '1', 'A3': '1',
            'B1': '1', 'B2': '1', 'B3': '1', 'B4': '1',
            'C1': '3', 'C1_percent': '10',  # 低于标准10%
            'C2': '1', 'C3': '1', 'C4': '1', 'C5': '1',
            'D1': '1', 'D2': '1', 'D3': '1',
            'E1': '1', 'E2': '1', 'E3': '1', 'E4': '1'
        }
        
        response = self.client.post('/indicators', data=data, follow_redirects=False)
        self.assertEqual(response.status_code, 302)

    def test_result_page_with_veto(self):
        """测试结果页面 - 触发否决"""
        with self.client.session_transaction() as sess:
            sess['veto_triggered'] = True
            sess['veto_reason'] = '环保红线'
            sess['company_data'] = {'company_name': '测试公司'}
        
        response = self.client.get('/result')
        self.assertEqual(response.status_code, 200)

    def test_result_page_without_veto(self):
        """测试结果页面 - 正常评估"""
        with self.client.session_transaction() as sess:
            sess['veto_triggered'] = False
            sess['report'] = '测试报告内容'
            sess['total_score'] = 85.5
            sess['rating'] = ('A', '优秀', '非常优质项目', '积极争取')
            sess['company_data'] = {'company_name': '测试公司'}
        
        response = self.client.get('/result')
        self.assertEqual(response.status_code, 200)

    def test_evaluated_list(self):
        """测试已评估列表页面"""
        response = self.client.get('/evaluated')
        self.assertEqual(response.status_code, 200)

    def test_evaluated_list_with_search(self):
        """测试已评估列表搜索功能"""
        response = self.client.get('/evaluated?q=测试')
        self.assertEqual(response.status_code, 200)

    def test_session_persistence(self):
        """测试会话数据持久性"""
        with self.client.session_transaction() as sess:
            sess['test_key'] = 'test_value'
        
        with self.client.session_transaction() as sess:
            self.assertEqual(sess.get('test_key'), 'test_value')


if __name__ == '__main__':
    unittest.main()
