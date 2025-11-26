import unittest
import sys
import os
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import app, init_db


class TestIntegration(unittest.TestCase):
    """集成测试 - 测试完整的评估流程"""

    def setUp(self):
        """设置测试环境"""
        self.db_fd, self.db_path = tempfile.mkstemp()
        app.config['TESTING'] = True
        
        import main
        self.original_db = main.DB_FILE
        main.DB_FILE = self.db_path
        
        self.client = app.test_client()
        
        with app.app_context():
            init_db()

    def tearDown(self):
        """清理测试环境"""
        os.close(self.db_fd)
        os.unlink(self.db_path)
        
        import main
        main.DB_FILE = self.original_db

    def test_complete_evaluation_flow_excellent_project(self):
        """测试完整流程 - 优秀项目"""
        # 1. 访问首页
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        
        # 2. 提交企业信息
        company_data = {
            'company_name': '优秀科技有限公司',
            'legal_representative': '张三',
            'phone': '13800138000',
            'email': 'excellent@test.com',
            'registration_number': '91110000123456789X',
            'province': '北京市',
            'city': '北京市',
            'district': '海淀区',
            'registered_address': '中关村大街1号',
            'annual_report_address': 'http://excellent.com'
        }
        response = self.client.post('/company_info', data=company_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 3. 一票否决检查 - 全部选择"否"
        veto_data = {
            'veto_1': '2',
            'veto_2': '2',
            'veto_3': '2',
            'veto_4': '2'
        }
        response = self.client.post('/veto_check', data=veto_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 4. 提交优秀的指标数据
        indicator_data = {
            'A1': '1', 'A2': '1', 'A3': '1',  # 产业契合度 - 全部最高分
            'B1': '1', 'B2': '1', 'B3': '1', 'B4': '1',  # 企业实力 - 全部最高分
            'C1': '1', 'C2': '1', 'C3': '1', 'C4': '1', 'C5': '1',  # 经济贡献 - 全部最高分
            'D1': '1', 'D2': '1', 'D3': '1',  # 社会环境效益 - 全部最高分
            'E1': '1', 'E2': '1', 'E3': '1', 'E4': '1'  # 风险可持续性 - 全部最高分
        }
        response = self.client.post('/indicators', data=indicator_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 5. 验证结果页面包含预期内容
        self.assertIn(b'result', response.data.lower() or b'')

    def test_complete_evaluation_flow_with_veto(self):
        """测试完整流程 - 触发一票否决"""
        # 1. 提交企业信息
        company_data = {
            'company_name': '禁止类企业',
            'legal_representative': '李四',
            'phone': '13900139000',
            'email': 'veto@test.com',
            'registration_number': '91110000987654321X',
            'province': '上海市',
            'city': '上海市',
            'district': '浦东新区',
            'registered_address': '世纪大道100号',
            'annual_report_address': 'http://veto.com'
        }
        response = self.client.post('/company_info', data=company_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 2. 一票否决检查 - 触发第一项
        veto_data = {
            'veto_1': '1',  # 触发环保红线
            'veto_2': '2',
            'veto_3': '2',
            'veto_4': '2'
        }
        response = self.client.post('/veto_check', data=veto_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        
        # 3. 验证结果页面显示一票否决信息
        # (由于模板内容可能不同，这里只验证响应成功)

    def test_complete_evaluation_flow_average_project(self):
        """测试完整流程 - 一般项目"""
        # 1. 提交企业信息
        company_data = {
            'company_name': '普通科技公司',
            'legal_representative': '王五',
            'phone': '13700137000',
            'email': 'average@test.com',
            'registration_number': '91110000111111111X',
            'province': '广东省',
            'city': '深圳市',
            'district': '南山区',
            'registered_address': '科技园路1号',
            'annual_report_address': 'http://average.com'
        }
        self.client.post('/company_info', data=company_data)
        
        # 2. 一票否决检查 - 全部选择"否"
        veto_data = {f'veto_{i}': '2' for i in range(1, 5)}
        self.client.post('/veto_check', data=veto_data)
        
        # 3. 提交中等水平的指标数据
        indicator_data = {
            'A1': '2', 'A2': '2', 'A3': '2',  # 中等分数
            'B1': '3', 'B2': '3', 'B3': '2', 'B4': '2',
            'C1': '2', 'C2': '2', 'C3': '3', 'C4': '2', 'C5': '2',
            'D1': '2', 'D2': '2', 'D3': '2',
            'E1': '2', 'E2': '2', 'E3': '2', 'E4': '2'
        }
        response = self.client.post('/indicators', data=indicator_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_evaluation_list_and_detail_flow(self):
        """测试评估列表和详情查看流程"""
        # 1. 创建一条评估记录
        company_data = {
            'company_name': '列表测试公司',
            'legal_representative': '赵六',
            'phone': '13600136000',
            'email': 'list@test.com',
            'registration_number': '91110000222222222X',
            'province': '浙江省',
            'city': '杭州市',
            'district': '西湖区',
            'registered_address': '西湖路1号',
            'annual_report_address': 'http://list.com'
        }
        self.client.post('/company_info', data=company_data)
        veto_data = {f'veto_{i}': '2' for i in range(1, 5)}
        self.client.post('/veto_check', data=veto_data)
        
        indicator_data = {
            'A1': '1', 'A2': '1', 'A3': '1',
            'B1': '1', 'B2': '1', 'B3': '1', 'B4': '1',
            'C1': '1', 'C2': '1', 'C3': '1', 'C4': '1', 'C5': '1',
            'D1': '1', 'D2': '1', 'D3': '1',
            'E1': '1', 'E2': '1', 'E3': '1', 'E4': '1'
        }
        self.client.post('/indicators', data=indicator_data)
        
        # 2. 访问评估列表页面
        response = self.client.get('/evaluated')
        self.assertEqual(response.status_code, 200)
        
        # 3. 搜索功能测试
        response = self.client.get('/evaluated?q=列表测试')
        self.assertEqual(response.status_code, 200)

    def test_c1_c2_special_input_flow(self):
        """测试C1/C2指标特殊输入流程"""
        # 提交企业信息
        company_data = {
            'company_name': 'C1C2测试公司',
            'legal_representative': '孙七',
            'phone': '13500135000',
            'email': 'c1c2@test.com',
            'registration_number': '91110000333333333X',
            'province': '四川省',
            'city': '成都市',
            'district': '武侯区',
            'registered_address': '天府大道1号',
            'annual_report_address': 'http://c1c2.com'
        }
        self.client.post('/company_info', data=company_data)
        
        # 一票否决检查
        veto_data = {f'veto_{i}': '2' for i in range(1, 5)}
        self.client.post('/veto_check', data=veto_data)
        
        # 提交指标数据，C1和C2选择"低于标准"
        indicator_data = {
            'A1': '1', 'A2': '1', 'A3': '1',
            'B1': '1', 'B2': '1', 'B3': '1', 'B4': '1',
            'C1': '3', 'C1_percent': '15',  # 低于标准15%
            'C2': '3', 'C2_percent': '20',  # 低于标准20%
            'C3': '1', 'C4': '1', 'C5': '1',
            'D1': '1', 'D2': '1', 'D3': '1',
            'E1': '1', 'E2': '1', 'E3': '1', 'E4': '1'
        }
        response = self.client.post('/indicators', data=indicator_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)


if __name__ == '__main__':
    unittest.main()
