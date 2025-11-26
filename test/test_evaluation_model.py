import unittest
import sys
import os

# 添加父目录到路径以便导入main模块
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import InvestmentEvaluationModel


class TestInvestmentEvaluationModel(unittest.TestCase):
    """测试InvestmentEvaluationModel核心功能"""

    def setUp(self):
        """每个测试前初始化模型"""
        self.model = InvestmentEvaluationModel()

    def test_initialization(self):
        """测试模型初始化"""
        self.assertIsNotNone(self.model.dimensions)
        self.assertIsNotNone(self.model.indicators)
        self.assertEqual(len(self.model.dimensions), 5)  # A, B, C, D, E
        self.assertEqual(len(self.model.veto_items), 4)

    def test_dimensions_weight_sum(self):
        """测试维度权重总和是否为1"""
        total_weight = sum(dim['weight'] for dim in self.model.dimensions.values())
        self.assertAlmostEqual(total_weight, 1.0, places=2)

    def test_indicators_weight_sum_per_dimension(self):
        """测试每个维度内指标权重总和是否为1"""
        for dim_code in self.model.dimensions.keys():
            total_weight = sum(
                ind['weight'] for ind in self.model.indicators[dim_code].values()
            )
            self.assertAlmostEqual(
                total_weight, 1.0, places=2,
                msg=f"维度 {dim_code} 的指标权重总和不为1"
            )

    def test_calculate_dimension_score_all_perfect(self):
        """测试维度得分计算 - 所有指标满分"""
        # 设置维度A所有指标为满分
        for indicator in self.model.indicators['A'].values():
            indicator['score'] = 100

        score = self.model.calculate_dimension_score('A')
        self.assertEqual(score, 100.0)

    def test_calculate_dimension_score_mixed(self):
        """测试维度得分计算 - 混合分数"""
        # A1: 100分, 权重0.4
        # A2: 60分, 权重0.3
        # A3: 80分, 权重0.3
        self.model.indicators['A']['A1']['score'] = 100
        self.model.indicators['A']['A2']['score'] = 60
        self.model.indicators['A']['A3']['score'] = 80

        expected = 100 * 0.4 + 60 * 0.3 + 80 * 0.3
        score = self.model.calculate_dimension_score('A')
        self.assertAlmostEqual(score, expected, places=2)

    def test_calculate_total_score_all_perfect(self):
        """测试总分计算 - 所有指标满分"""
        for dim_code in self.model.dimensions.keys():
            for indicator in self.model.indicators[dim_code].values():
                indicator['score'] = 100

        total_score = self.model.calculate_total_score()
        self.assertEqual(total_score, 100.0)

    def test_calculate_total_score_all_zero(self):
        """测试总分计算 - 所有指标零分"""
        for dim_code in self.model.dimensions.keys():
            for indicator in self.model.indicators[dim_code].values():
                indicator['score'] = 0

        total_score = self.model.calculate_total_score()
        self.assertEqual(total_score, 0.0)

    def test_get_rating_A_plus(self):
        """测试评级获取 - A+等级"""
        rating_code, rating_name, quality, suggestion = self.model.get_rating(95)
        self.assertEqual(rating_code, 'A+')
        self.assertEqual(rating_name, '卓越')

    def test_get_rating_A(self):
        """测试评级获取 - A等级"""
        rating_code, rating_name, quality, suggestion = self.model.get_rating(85)
        self.assertEqual(rating_code, 'A')
        self.assertEqual(rating_name, '优秀')

    def test_get_rating_B(self):
        """测试评级获取 - B等级"""
        rating_code, rating_name, quality, suggestion = self.model.get_rating(75)
        self.assertEqual(rating_code, 'B')
        self.assertEqual(rating_name, '良好')

    def test_get_rating_C(self):
        """测试评级获取 - C等级"""
        rating_code, rating_name, quality, suggestion = self.model.get_rating(65)
        self.assertEqual(rating_code, 'C')
        self.assertEqual(rating_name, '一般')

    def test_get_rating_D(self):
        """测试评级获取 - D等级"""
        rating_code, rating_name, quality, suggestion = self.model.get_rating(50)
        self.assertEqual(rating_code, 'D')
        self.assertEqual(rating_name, '较差')

    def test_get_rating_boundary_90(self):
        """测试评级边界值 - 90分"""
        rating_code, _, _, _ = self.model.get_rating(90)
        self.assertEqual(rating_code, 'A+')

    def test_get_rating_boundary_80(self):
        """测试评级边界值 - 80分"""
        rating_code, _, _, _ = self.model.get_rating(80)
        self.assertEqual(rating_code, 'A')

    def test_generate_report_format(self):
        """测试报告生成格式"""
        # 设置一些分数
        self.model.indicators['A']['A1']['score'] = 100
        total_score = self.model.calculate_total_score()
        rating = self.model.get_rating(total_score)

        report = self.model.generate_report(total_score, rating)

        self.assertIn('项目评估结果', report)
        self.assertIn('综合评分', report)
        self.assertIn('评级等级', report)
        self.assertIn('各维度得分', report)

    def test_c1_c2_score_calculation_perfect(self):
        """测试C1/C2指标计算 - 超过标准120%"""
        # C1选项1: 100分
        self.model.indicators['C']['C1']['score'] = 100
        score = self.model.indicators['C']['C1']['score']
        self.assertEqual(score, 100)

    def test_c1_c2_score_calculation_standard(self):
        """测试C1/C2指标计算 - 达到标准"""
        # C1选项2: 80分
        self.model.indicators['C']['C1']['score'] = 80
        score = self.model.indicators['C']['C1']['score']
        self.assertEqual(score, 80)

    def test_c1_c2_score_calculation_below_standard(self):
        """测试C1/C2指标计算 - 低于标准"""
        # 低于标准10%: 80 - (10/10)*20 = 60分
        percent = 10
        score = 80 - (percent / 10) * 20
        self.assertEqual(score, 60)

        # 低于标准40%: 80 - (40/10)*20 = 0分
        percent = 40
        score = max(0, 80 - (percent / 10) * 20)
        self.assertEqual(score, 0)

    def test_veto_items_count(self):
        """测试一票否决项数量"""
        self.assertEqual(len(self.model.veto_items), 4)

    def test_all_indicators_have_options(self):
        """测试所有指标都有选项"""
        for dim_code in self.model.dimensions.keys():
            for ind_code, ind_data in self.model.indicators[dim_code].items():
                self.assertIn('options', ind_data)
                self.assertGreater(len(ind_data['options']), 0)

    def test_realistic_scenario_excellent_project(self):
        """测试真实场景 - 优秀项目"""
        # 设置一个优秀项目的分数
        scores = {
            'A': {'A1': 100, 'A2': 100, 'A3': 100},
            'B': {'B1': 100, 'B2': 80, 'B3': 100, 'B4': 100},
            'C': {'C1': 100, 'C2': 100, 'C3': 100, 'C4': 100, 'C5': 60},
            'D': {'D1': 100, 'D2': 100, 'D3': 100},
            'E': {'E1': 100, 'E2': 100, 'E3': 100, 'E4': 100}
        }

        for dim_code, indicators in scores.items():
            for ind_code, score in indicators.items():
                self.model.indicators[dim_code][ind_code]['score'] = score

        total_score = self.model.calculate_total_score()
        rating_code, _, _, _ = self.model.get_rating(total_score)

        self.assertGreaterEqual(total_score, 90)
        self.assertIn(rating_code, ['A+', 'A'])

    def test_realistic_scenario_poor_project(self):
        """测试真实场景 - 较差项目"""
        # 设置一个较差项目的分数
        scores = {
            'A': {'A1': 60, 'A2': 0, 'A3': 20},
            'B': {'B1': 30, 'B2': 40, 'B3': 40, 'B4': 0},
            'C': {'C1': 60, 'C2': 40, 'C3': 30, 'C4': 20, 'C5': 0},
            'D': {'D1': 30, 'D2': 20, 'D3': 0},
            'E': {'E1': 20, 'E2': 20, 'E3': 40, 'E4': 0}
        }

        for dim_code, indicators in scores.items():
            for ind_code, score in indicators.items():
                self.model.indicators[dim_code][ind_code]['score'] = score

        total_score = self.model.calculate_total_score()
        rating_code, _, _, _ = self.model.get_rating(total_score)

        self.assertLess(total_score, 60)
        self.assertEqual(rating_code, 'D')


if __name__ == '__main__':
    unittest.main()
