class InvestmentEvaluationModel:
    def __init__(self):
        """
        初始化招商引资评估模型
        定义评估维度、指标、权重、评分标准和一票否决机制
        """
        # 评估维度的定义：维度代码 -> 维度信息字典
        # 维度信息包含:
        #   'name': 维度名称
        #   'weight': 维度权重（占总分的比例）
        self.dimensions = {
            'A': {'name': '产业契合度', 'weight': 0.15},
            'B': {'name': '企业实力', 'weight': 0.25},
            'C': {'name': '经济贡献', 'weight': 0.30},
            'D': {'name': '社会与环境效益', 'weight': 0.15},
            'E': {'name': '风险与可持续性', 'weight': 0.15}
        }

        # 指标的定义：维度代码 -> 指标字典
        # 指标字典: 指标代码 -> 指标信息
        # 指标信息包含:
        #   'name': 指标名称
        #   'weight': 指标在维度内的权重
        #   'score': 指标得分（初始为0）
        #   'options': 指标选项列表（用户选择的依据）
        self.indicators = {
            'A': {
                'A1': {'name': '政策符合度', 'weight': 0.40, 'score': 0, 'options': [
                    '鼓励类(100分)',
                    '允许类(60分)',
                    '限制类(0分)',
                    '禁止类(一票否决)'
                ]},
                'A2': {'name': '地方规划契合度', 'weight': 0.30, 'score': 0, 'options': [
                    '高度契合(100分)',
                    '一般契合(60分)',
                    '不契合(0分)'
                ]},
                'A3': {'name': '产业链协同度', 'weight': 0.30, 'score': 0, 'options': [
                    '能为核心企业提供配套/强链补链(100分)',
                    '属于集群新增环节(80分)',
                    '与现有产业无关(20分)'
                ]}
            },
            'B': {
                'B1': {'name': '投资方行业地位', 'weight': 0.30, 'score': 0, 'options': [
                    '世界500强/行业独角兽(100分)',
                    '国内细分市场龙头(80分)',
                    '知名企业(60分)',
                    '一般企业(30分)'
                ]},
                'B2': {'name': '技术先进性', 'weight': 0.25, 'score': 0, 'options': [
                    '国际领先(100分)',
                    '国内领先(80分)',
                    '国内先进(60分)',
                    '成熟技术(40分)'
                ]},
                'B3': {'name': '团队资质', 'weight': 0.20, 'score': 0, 'options': [
                    '核心团队有知名企业成功经历、研发团队硕士以上学历占比高(100分)',
                    '资质一般(40分)'
                ]},
                'B4': {'name': '财务状况', 'weight': 0.25, 'score': 0, 'options': [
                    '母公司近三年连续盈利、资产负债率健康(100分)',
                    '业绩波动或微亏(60分)',
                    '连续亏损(0分)'
                ]}
            },
            'C': {
                'C1': {'name': '亩均投资强度', 'weight': 0.20, 'score': 0, 'options': [
                    '≥预定标准的120%(100分)',
                    '达到预定标准(80分)',
                    '低于标准(输入低于比例计算得分)'
                ]},
                'C2': {'name': '亩均税收', 'weight': 0.30, 'score': 0, 'options': [
                    '≥预定标准的150%(100分)',
                    '达到预定标准(80分)',
                    '低于标准(输入低于比例计算得分)'
                ]},
                'C3': {'name': '营收规模', 'weight': 0.20, 'score': 0, 'options': [
                    '≥10亿元(100分)',
                    '5-10亿(80分)',
                    '1-5亿(60分)',
                    '1亿以下(30分)'
                ]},
                'C4': {'name': '就业带动', 'weight': 0.15, 'score': 0, 'options': [
                    '创造大量高质量(研发类)岗位(100分)',
                    '创造普通岗位(60分)',
                    '就业带动弱(20分)'
                ]},
                'C5': {'name': '创汇能力', 'weight': 0.15, 'score': 0, 'options': [
                    '年创汇≥1000万美元(100分)',
                    '年创汇500-1000万美元(60分)',
                    '年创汇100-500万美元(30分)',
                    '无创汇(0分)'
                ]}
            },
            'D': {
                'D1': {'name': '环境友好度', 'weight': 0.40, 'score': 0, 'options': [
                    '零排放、绿色工厂(100分)',
                    '达到国家环保标准(60分)',
                    '接近标准(30分)',
                    '有污染风险(0分)'
                ]},
                'D2': {'name': '人才吸引效应', 'weight': 0.30, 'score': 0, 'options': [
                    '能引入大量博士、高级职称人才(100分)',
                    '能吸引本科以上人才(60分)',
                    '无特殊吸引(20分)'
                ]},
                'D3': {'name': '品牌与形象提升', 'weight': 0.30, 'score': 0, 'options': [
                    '极大提升区域品牌知名度(100分)',
                    '有一定提升作用(60分)',
                    '无作用(0分)'
                ]}
            },
            'E': {
                'E1': {'name': '市场风险', 'weight': 0.30, 'score': 0, 'options': [
                    '市场需求稳定,前景广阔(100分)',
                    '市场竞争激烈(60分)',
                    '市场不确定性高(20分)'
                ]},
                'E2': {'name': '技术风险', 'weight': 0.25, 'score': 0, 'options': [
                    '技术非常成熟(100分)',
                    '技术仍在迭代(60分)',
                    '技术路线有颠覆风险(20分)'
                ]},
                'E3': {'name': '投资保障', 'weight': 0.25, 'score': 0, 'options': [
                    '资金到位计划清晰,自有资金比例高(100分)',
                    '依赖银行贷款且未落实(40分)'
                ]},
                'E4': {'name': '能耗水平', 'weight': 0.20, 'score': 0, 'options': [
                    '单位产值能耗远低于行业均值(100分)',
                    '达到行业均值(60分)',
                    '高于均值(0分)'
                ]}
            }
        }

        # 一票否决项列表: 包含所有可能触发项目否决的条件描述
        self.veto_items = [
            "环保红线:项目属于国家明令禁止或淘汰的落后产能，或环评绝对无法通过",
            "安全红线:项目存在重大安全隐患，且无法有效整改",
            "诚信红线:投资方有严重失信记录、重大欺诈行为或虚假投资意向",
            "法律红线:项目严重违反国家法律法规或产业政策"
        ]

        # 评分等级与决策建议: 评级代码 -> 评级信息
        # 评级信息包含:
        #   'min_score': 该评级的最低分数
        #   'max_score': 该评级的最高分数
        #   'name': 评级名称
        #   'quality': 项目品质定性描述
        #   'suggestion': 决策建议
        self.rating_scale = {
            'A+': {'min_score': 90, 'max_score': 100, 'name': '卓越', 'quality': '绝对优质项目',
                   'suggestion': '全力争取,给予最优政策,重点保障要素资源'},
            'A': {'min_score': 80,
                  'max_score': 89.99,
                  'name': '优秀',
                  'quality': '非常优质项目',
                  'suggestion': '积极争取,给予有竞争力的政策支持'},
            'B': {'min_score': 70,
                  'max_score': 79.99,
                  'name': '良好',
                  'quality': '优质项目',
                  'suggestion': '可以引进,按标准政策给予支持,持续跟踪'},
            'C': {'min_score': 60,
                  'max_score': 69.99,
                  'name': '一般',
                  'quality': '普通项目',
                  'suggestion': '谨慎引进,需重新谈判条款,严格审查风险'},
            'D': {'min_score': 0,
                  'max_score': 59.99,
                  'name': '较差',
                  'quality': '落后项目',
                  'suggestion': '原则上不予引进,除非在某些维度有战略性价值'}
        }

        # 存储用户输入的数据
        self.project_data = {}  # 存储项目指标数据
        self.veto_data = {}  # 存储一票否决数据

    def display_menu(self, title, options):
        """
        显示菜单选项
        :param title: 菜单标题
        :param options: 选项列表
        """
        print(f"\n{title}")
        print("-" * 50)
        for i, option in enumerate(options, 1):  # 从1开始编号
            print(f"{i}. {option}")
        print("-" * 50)

    def get_user_choice(self, prompt, min_val=1, max_val=None):
        """
        获取用户选择
        :param prompt: 提示信息
        :param min_val: 最小可选值
        :param max_val: 最大可选值
        :return: 用户选择的整数值
        """
        while True:
            try:
                choice = int(input(prompt))
                # 验证选择是否在有效范围内
                if max_val is None:
                    if choice >= min_val:
                        return choice
                elif min_val <= choice <= max_val:
                    return choice
                print(f"输入无效，请输入{min_val}-{max_val}之间的数字")
            except ValueError:
                print("请输入有效的数字")

    def input_veto_conditions(self):
        """
        输入一票否决条件
        :return: 如果没有触发一票否决返回True，否则返回False
        """
        print("\n第一步：检查一票否决条件")
        print("=" * 50)

        # 遍历所有一票否决项
        for i, item in enumerate(self.veto_items, 1):  # 从1开始编号
            print(f"\n红线指标{i}: {item}")
            choice = self.get_user_choice("是否触发此红线? (1.是 2.否): ", 1, 2)

            # 如果用户选择了"是"，触发一票否决
            if choice == 1:
                print("\n" + "=" * 50)
                print(f"⚠️项目触发一票否决条件 - {item}")
                print("项目评估终止。")
                return False  # 返回False表示触发否决

        return True  # 所有否决项都未触发

    def input_indicator_data(self):
        """
        输入所有指标数据
        :return: 如果成功输入所有指标数据返回True，如果触发一票否决返回False
        """
        print("\n" + "=" * 50)
        print("第二步：输入项目指标数据")
        print("=" * 50)

        # 遍历所有维度
        for dim_code, dim_data, in self.dimensions.items():
            print(f"\n▶ 维度 {dim_code}: {dim_data['name']} (权重: {dim_data['weight'] * 100}%)")

            # 遍历维度下的所有指标
            for ind_code, ind_data in self.indicators[dim_code].items():
                # 特殊处理A1指标（政策符合度）
                if ind_code == 'A1':
                    self.display_menu(f"{ind_code}: {ind_data['name']}", ind_data['options'])
                    choice = self.get_user_choice("请选择: ", 1, len(ind_data['options']))

                    # 检查是否触发一票否决（选择禁止类）
                    if choice == 4:
                        print("\n⚠️项目属于禁止类产业，触发一票否决！")
                        print("项目评估终止。")
                        return False

                    # 设置A1得分
                    scores = [100, 60, 0]  # 对应前三个选项的分数
                    ind_data['score'] = scores[choice - 1] if choice <= 3 else 0
                    continue  # 跳过当前指标的其他处理

                # 处理其他指标
                self.display_menu(f"{ind_code}: {ind_data['name']}", ind_data['options'])

                # 特殊处理需要数值输入的指标（亩均投资强度和亩均税收）
                if ind_code in ['C1', 'C2']:
                    choice = self.get_user_choice("请选择: ", 1, len(ind_data['options']))

                    # 如果选择"低于标准"，需要额外输入百分比
                    if choice == 3:
                        percent = float(input("请输入低于标准的百分比 (例如输入10表示低于10%): "))
                        # 计算得分规则：每低于标准10%减20分
                        score = 80 - (percent / 10) * 20
                        ind_data['score'] = max(0, score)  # 得分不能低于0
                    else:
                        scores = [100, 80]  # 前两个选项的分数
                        ind_data['score'] = scores[choice - 1]
                else:
                    # 处理普通选项指标
                    choice = self.get_user_choice("请选择: ", 1, len(ind_data['options']))

                    # 根据指标类型设置得分
                    # 不同指标有不同的分数映射规则
                    if ind_code == 'A2':
                        scores = [100, 60, 0]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'A3':
                        scores = [100, 80, 20]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'B1':
                        scores = [100, 80, 60, 30]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'B2':
                        scores = [100, 80, 60, 40]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'B3':
                        scores = [100, 40]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'B4':
                        scores = [100, 60, 0]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'C3':
                        scores = [100, 80, 60, 30]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'C4':
                        scores = [100, 60, 20]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'C5':
                        scores = [100, 60, 30, 0]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'D1':
                        scores = [100, 60, 30, 0]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'D2':
                        scores = [100, 60, 20]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'D3':
                        scores = [100, 60, 0]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'E1':
                        scores = [100, 60, 20]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'E2':
                        scores = [100, 60, 20]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'E3':
                        scores = [100, 40]
                        ind_data['score'] = scores[choice - 1]
                    elif ind_code == 'E4':
                        scores = [100, 60, 0]
                        ind_data['score'] = scores[choice - 1]

        return True  # 所有指标数据输入完成

    def calculate_dimension_score(self, dimension_code):
        """
        计算维度ABCDE的得分
        :param dimension_code: 维度A、B、C、D、E
        :return: 维度得分
        """
        total_score = 0
        # 遍历维度下的所有指标
        for indicator_data in self.indicators[dimension_code].values():
            # indicator_data得到键A1...E4的值{'name': '政策符合度', 'weight': 0.40, 'score': 0, 'options': [
            #                     '鼓励类(100分)',
            #                     '允许类(60分)',
            #                     '限制类(0分)',
            #                     '禁止类(一票否决)'
            #                 ]}...
            # 指标得分乘以指标权重
            total_score += indicator_data['score'] * indicator_data['weight']
        return total_score

    def calculate_total_score(self):
        """
        计算综合得分S
        :return: 项目综合得分
        """
        total_score = 0
        # 遍历所有维度(A、B、C、D、E)
        # 计算ABCDE的加权后的分，即综合得分S
        # dim_code是dimensions的键（ABCDE），dim_data是dimensions的值（'name': '产业契合度', 'weight': 0.15...）
        for dim_code, dim_data in self.dimensions.items():
            # 维度得分乘以维度权重
            dimension_score = self.calculate_dimension_score(dim_code)
            total_score += dimension_score * dim_data['weight']
        return total_score

    def get_rating(self, total_score):
        """
        根据综合得分获取评级(A+、A、B、C、D)
        :param total_score: 综合得分
        :return: 评级代码, 评级名称, 项目品质定性, 决策建议
        """
        # 遍历所有评级标准
        # rating_code是rating_scale的键（A+、A、B、C、D），
        # rating_data是rating_scale的值{'min_score': 90, 'max_score': 100, 'name': '卓越', 'quality': '绝对优质项目','suggestion': '全力争取,给予最优政策,重点保障要素资源'}...
        for rating_code, rating_data in self.rating_scale.items():
            # 检查分数是否在评级范围内
            if rating_data['min_score'] <= total_score <= rating_data['max_score']:
                return (rating_code, rating_data['name'],
                        rating_data['quality'], rating_data['suggestion'])
        # 如果分数不在任何评级范围内，返回未知
        return "未知", "未知", "无法确定", "无法提供建议"

    def generate_report(self, total_score, rating):
        """
        生成评估报告
        :param total_score: 综合得分
        :param rating: 评级信息元组 (评级代码, 评级名称, 项目品质定性, 决策建议)
        :return: 报告字符串
        """
        # 解包评级信息
        rating_code, rating_name, quality, suggestion = rating

        report = "\n" + "=" * 50
        report += "\n项目评估结果"
        report += "\n" + "=" * 50

        # 添加报告头部信息
        report += f"\n综合评分（S）: {total_score:.2f}"
        report += f"\n评级等级: {rating_code}({rating_name})"
        report += f"\n项目品质定性: {quality}"
        report += f"\n决策建议: {suggestion}\n"

        report += "\n各维度得分:"

        # 获取所有维度代码
        dim_codes = list(self.dimensions.keys())
        # dim_codes = （A、B、C、D、E）
        # ensumerate 遍历函数
        # 遍历所有维度(A、B、C、D、E)
        for i, dim_code in enumerate(dim_codes):
            dim_data = self.dimensions[dim_code]
            # 计算维度得分
            dim_score = self.calculate_dimension_score(dim_code)
            # 添加维度信息
            report += f"\n{dim_code}. {dim_data['name']}: {dim_score:.2f} (权重: {dim_data['weight'] * 100}%)"

            # 添加维度下的指标信息
            for ind_code, ind_data in self.indicators[dim_code].items():
                report += f"\n  {ind_code}: {ind_data['name']}: {ind_data['score']}分 (权重: {ind_data['weight'] * 100}%)"

            # 在维度之间添加空行
            if i < len(dim_codes) - 1:
                report += "\n"

        return report

    def show_exit_menu(self):
        """
        显示退出或重新评估菜单
        返回: True表示继续评估，False表示退出
        """
        print("\n" + "=" * 50)
        print("1. 重新评估")
        print("2. 退出系统")
        print("=" * 50)
        choice = self.get_user_choice("请选择操作: ", 1, 2)

        if choice == 1:
            self.__init__()  # 重置数据
            print('\n')
            return True  # 继续评估
        else:
            print("\n系统已退出！")
            return False  # 退出评估

    def run(self):
        """
        运行评估系统主流程（修正退出问题）
        """
        while True:
            print("=" * 50)
            print("招商引资项目评估系统")
            print("=" * 50)

            # 第一步：检查一票否决条件
            # 触发否决条件的话，self.input_veto_conditions()如果返回F，则 if not F 就是 T ，就return终止
            if not self.input_veto_conditions():
                if not self.show_exit_menu():  # 修改：获取用户选择
                    return
                continue  # 选择重新评估则继续循环

            # 第二步：输入指标数据
            if not self.input_indicator_data():
                if not self.show_exit_menu():  # 修改：获取用户选择
                    return
                continue

            # 计算总分
            total_score = self.calculate_total_score()

            # 获取评级信息
            rating = self.get_rating(total_score)

            # 生成报告
            report = self.generate_report(total_score, rating)

            # 显示报告
            print(report)

            # 显示评估后选项
            if not self.show_exit_menu():
                return


# Flask代码
from flask import Flask, render_template, request, redirect, url_for, flash, session
import json
import mysql.connector
from mysql.connector import pooling
from datetime import datetime
from config import DB_CONFIG, POOL_CONFIG

app = Flask(__name__)
app.secret_key = 'investment_evaluation_secret_key'

# 创建模板文件夹
import os
if not os.path.exists('templates'):
    os.makedirs('templates')

# 创建静态文件夹
if not os.path.exists('static'):
    os.makedirs('static')

# 创建MySQL连接池
try:
    connection_pool = mysql.connector.pooling.MySQLConnectionPool(
        **DB_CONFIG,
        **POOL_CONFIG
    )
    print("MySQL连接池创建成功")
except mysql.connector.Error as err:
    print(f"MySQL连接池创建失败: {err}")
    connection_pool = None

def init_db():
    """初始化数据库表结构"""
    try:
        conn = connection_pool.get_connection()
        cursor = conn.cursor()
        
        # MySQL语法：使用AUTO_INCREMENT和DATETIME
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS evaluations (
                id INT AUTO_INCREMENT PRIMARY KEY,
                company_name VARCHAR(255),
                legal_representative VARCHAR(100),
                phone VARCHAR(20),
                email VARCHAR(100),
                registration_number VARCHAR(100),
                province VARCHAR(50),
                city VARCHAR(50),
                district VARCHAR(50),
                registered_address TEXT,
                annual_report_address TEXT,
                veto_triggered TINYINT(1),
                veto_reason TEXT,
                total_score DECIMAL(10,2),
                rating_code VARCHAR(10),
                rating_name VARCHAR(50),
                quality VARCHAR(100),
                suggestion TEXT,
                report TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_company_name (company_name),
                INDEX idx_created_at (created_at)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')
        
        conn.commit()
        cursor.close()
        conn.close()
        print("数据库表初始化成功")
    except mysql.connector.Error as err:
        print(f"数据库初始化失败: {err}")

def get_db():
    """获取数据库连接"""
    try:
        return connection_pool.get_connection()
    except mysql.connector.Error as err:
        print(f"获取数据库连接失败: {err}")
        return None

def save_evaluation(company_data, veto_triggered, veto_reason, total_score, rating, report):
    """保存评估结果到数据库"""
    conn = get_db()
    if not conn:
        print("无法连接到数据库")
        return
    
    try:
        cursor = conn.cursor()
        rating_code = None
        rating_name = None
        quality = None
        suggestion = None
        if rating:
            rating_code, rating_name, quality, suggestion = rating
        
        created_at = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # MySQL使用%s作为占位符
        cursor.execute('''
            INSERT INTO evaluations (
                company_name, legal_representative, phone, email, registration_number,
                province, city, district, registered_address, annual_report_address,
                veto_triggered, veto_reason, total_score, rating_code, rating_name,
                quality, suggestion, report, created_at
            ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        ''', (
            company_data.get('company_name', ''),
            company_data.get('legal_representative', ''),
            company_data.get('phone', ''),
            company_data.get('email', ''),
            company_data.get('registration_number', ''),
            company_data.get('province', ''),
            company_data.get('city', ''),
            company_data.get('district', ''),
            company_data.get('registered_address', ''),
            company_data.get('annual_report_address', ''),
            1 if veto_triggered else 0,
            veto_reason if veto_triggered else None,
            total_score if not veto_triggered else None,
            rating_code if not veto_triggered else None,
            rating_name if not veto_triggered else None,                
            quality if not veto_triggered else None,
            suggestion if not veto_triggered else None,
            report if not veto_triggered else None,
            created_at,
        ))
        
        conn.commit()
        cursor.close()
    except mysql.connector.Error as err:
        print(f"保存评估结果失败: {err}")
        conn.rollback()
    finally:
        conn.close()

def fetch_all_evaluations():
    """获取所有评估记录"""
    conn = get_db()
    if not conn:
        return []
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute('''
            SELECT id, company_name, created_at, veto_triggered, veto_reason, rating_code 
            FROM evaluations 
            ORDER BY created_at DESC
        ''')
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except mysql.connector.Error as err:
        print(f"查询失败: {err}")
        conn.close()
        return []

def fetch_evaluations(search=None):
    """根据搜索条件获取评估记录"""
    conn = get_db()
    if not conn:
        return []
    
    try:
        cursor = conn.cursor(dictionary=True)
        if search:
            cursor.execute('''
                SELECT id, company_name, created_at, veto_triggered, rating_code 
                FROM evaluations 
                WHERE company_name LIKE %s 
                ORDER BY created_at DESC
            ''', (f'%{search}%',))
        else:
            cursor.execute('''
                SELECT id, company_name, created_at, veto_triggered, rating_code 
                FROM evaluations 
                ORDER BY created_at DESC
            ''')
        
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except mysql.connector.Error as err:
        print(f"查询失败: {err}")
        conn.close()
        return []

def fetch_evaluation_by_id(eid):
    """根据ID获取评估记录"""
    conn = get_db()
    if not conn:
        return None
    
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM evaluations WHERE id = %s', (eid,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return row
    except mysql.connector.Error as err:
        print(f"查询失败: {err}")
        conn.close()
        return None

def delete_evaluation(eid):
    """删除评估记录"""
    conn = get_db()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM evaluations WHERE id = %s', (eid,))
        conn.commit()
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"删除失败: {err}")
        conn.rollback()
        conn.close()

init_db()

# Flask路由
@app.route('/')
def index():
    """首页，选择评估方式"""
    return render_template('index.html')

@app.route('/company_info', methods=['GET', 'POST'])
def company_info():
    """企业信息录入页面"""
    if request.method == 'POST':
        # 获取企业信息
        company_data = {
            'company_name': request.form.get('company_name', ''),
            'legal_representative': request.form.get('legal_representative', ''),
            'phone': request.form.get('phone', ''),
            'email': request.form.get('email', ''),
            'registration_number': request.form.get('registration_number', ''),
            'province': request.form.get('province', ''),
            'city': request.form.get('city', ''),
            'district': request.form.get('district', ''),
            'registered_address': request.form.get('registered_address', ''),
            'annual_report_address': request.form.get('annual_report_address', '')
        }
        
        # 保存到session中
        session['company_data'] = company_data
        session['saved'] = False
        
        # 重定向到一票否决检查页面
        return redirect(url_for('veto_check'))
    
    return render_template('company_info.html')

@app.route('/veto_check', methods=['GET', 'POST'])
def veto_check():
    """一票否决检查页面"""
    model = InvestmentEvaluationModel()
    
    if request.method == 'POST':
        # 处理一票否决表单提交
        veto_triggered = False
        veto_reason = ""
        
        for i, item in enumerate(model.veto_items, 1):
            choice = request.form.get(f'veto_{i}')
            if choice == '1':  # 选择了"是"
                veto_triggered = True
                veto_reason = item
                break
        
        # 保存到session中，以便在结果页面使用
        session['veto_triggered'] = veto_triggered
        session['veto_reason'] = veto_reason
        
        if veto_triggered:
            # flash(f"项目触发一票否决条件 - {veto_reason}")
            return redirect(url_for('result'))
        else:
            # 没有触发一票否决，进入指标评估
            return redirect(url_for('indicators'))
     
    # 创建带索引的列表，以便在模板中使用
    indexed_veto_items = [(i+1, item) for i, item in enumerate(model.veto_items)]
    
    # 获取企业信息
    company_data = session.get('company_data', None)
    
    return render_template('veto_check.html', veto_items=indexed_veto_items, company_data=company_data)

@app.route('/indicators', methods=['GET', 'POST'])
def indicators():
    """指标评估页面"""
    model = InvestmentEvaluationModel()
    
    if request.method == 'POST':
        # 处理指标评估表单提交
        # 创建一个新的模型实例来存储用户输入的数据
        evaluation_model = InvestmentEvaluationModel()
        
        for dim_code in evaluation_model.dimensions.keys():
            for ind_code, ind_data in evaluation_model.indicators[dim_code].items():
                choice = request.form.get(ind_code)
                if choice:
                    choice = int(choice)
                    
                    # 特殊处理A1指标（政策符合度）
                    if ind_code == 'A1' and choice == 4:  # 禁止类
                        flash("项目属于禁止类产业，触发一票否决！")
                        session['veto_triggered'] = True
                        session['veto_reason'] = "项目属于禁止类产业"
                        return redirect(url_for('result'))
                    
                    # 特殊处理需要数值输入的指标（亩均投资强度和亩均税收）
                    if ind_code in ['C1', 'C2'] and choice == 3:  # 低于标准
                        percent_str = request.form.get(f'{ind_code}_percent')
                        if not percent_str or percent_str.strip() == '':
                            flash(f"请输入{ind_data['name']}低于标准的百分比")
                            return redirect(url_for('indicators'))
                        
                        percent = float(percent_str)
                        score = 80 - (percent / 10) * 20
                        ind_data['score'] = max(0, score)  # 得分不能低于0
                    else:
                        # 根据指标类型设置得分
                        if ind_code == 'A1' and choice <= 3:
                            scores = [100, 60, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'A2':
                            scores = [100, 60, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'A3':
                            scores = [100, 80, 20]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'B1':
                            scores = [100, 80, 60, 30]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'B2':
                            scores = [100, 80, 60, 40]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'B3':
                            scores = [100, 40]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'B4':
                            scores = [100, 60, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'C1' or ind_code == 'C2':
                            scores = [100, 80]
                            ind_data['score'] = scores[choice - 1] if choice <= 2 else 0
                        elif ind_code == 'C3':
                            scores = [100, 80, 60, 30]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'C4':
                            scores = [100, 60, 20]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'C5':
                            scores = [100, 60, 30, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'D1':
                            scores = [100, 60, 30, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'D2':
                            scores = [100, 60, 20]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'D3':
                            scores = [100, 60, 0]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'E1':
                            scores = [100, 60, 20]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'E2':
                            scores = [100, 60, 20]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'E3':
                            scores = [100, 40]
                            ind_data['score'] = scores[choice - 1]
                        elif ind_code == 'E4':
                            scores = [100, 60, 0]
                            ind_data['score'] = scores[choice - 1]
        
        # 计算总分
        total_score = evaluation_model.calculate_total_score()
        
        # 获取评级信息
        rating = evaluation_model.get_rating(total_score)
        
        # 生成报告
        report = evaluation_model.generate_report(total_score, rating)
        
        # 将报告保存到会话中
        session['report'] = report
        session['total_score'] = total_score
        session['rating'] = rating
        session['veto_triggered'] = False
        
        # 重定向到结果页面
        return redirect(url_for('result'))
    
    return render_template('indicators.html', dimensions=model.dimensions, indicators=model.indicators)

@app.route('/result')
def result():
    """结果页面"""
    veto_triggered = session.get('veto_triggered', False)
    veto_reason = session.get('veto_reason', None)
    saved = session.get('saved', False)
    
    if veto_triggered:
        company_data = session.get('company_data', None)
        if company_data and not saved:
            save_evaluation(company_data, True, veto_reason, None, None, None)
            session['saved'] = True
        return render_template('result.html', veto_triggered=True, veto_reason=veto_reason, company_data=company_data)
    
    report = session.get('report', '')
    total_score = session.get('total_score', 0)
    rating = session.get('rating', ('未知', '未知', '无法确定', '无法提供建议'))
    
    company_data = session.get('company_data', None)
    if company_data and not saved:
        save_evaluation(company_data, False, None, total_score, rating, report)
        session['saved'] = True
    return render_template('result.html', veto_triggered=False, report=report, total_score=total_score, rating=rating, company_data=company_data)

@app.route('/evaluated')
def evaluated_list():
    q = request.args.get('q', '').strip()
    evaluations = fetch_evaluations(q if q else None)
    return render_template('evaluated_list.html', evaluations=evaluations, q=q)

@app.route('/evaluated/<int:eid>')
def evaluated_detail(eid):
    evaluation = fetch_evaluation_by_id(eid)
    if not evaluation:
        flash('记录不存在')
        return redirect(url_for('evaluated_list'))
    return render_template('evaluation_detail.html', evaluation=evaluation)

@app.route('/evaluated/<path:name>/<int:eid>')
def evaluated_detail_with_name(name, eid):
    evaluation = fetch_evaluation_by_id(eid)
    if not evaluation:
        flash('记录不存在')
        return redirect(url_for('evaluated_list'))
    return render_template('evaluation_detail.html', evaluation=evaluation)

@app.route('/evaluated/<int:eid>/confirm_delete')
def evaluated_confirm_delete(eid):
    evaluation = fetch_evaluation_by_id(eid)
    if not evaluation:
        flash('记录不存在')
        return redirect(url_for('evaluated_list'))
    return render_template('confirm_delete.html', evaluation=evaluation)

@app.route('/evaluated/<int:eid>/delete', methods=['POST'])
def evaluated_delete(eid):
    delete_evaluation(eid)
    flash('记录已删除')
    return redirect(url_for('evaluated_list'))

@app.route('/evaluated/<path:name>/<int:eid>/delete', methods=['POST'])
def evaluated_delete_with_name(name, eid):
    delete_evaluation(eid)
    flash('记录已删除')
    return redirect(url_for('evaluated_list'))

# 程序入口
if __name__ == "__main__":
    # 命令行模式
    if len(os.sys.argv) > 1 and os.sys.argv[1] == '--cli':
        # 创建评估模型实例
        model = InvestmentEvaluationModel()
        # 运行评估系统
        model.run()
    else:
        # Web模式
        app.run(host='0.0.0.0', port=5002, debug=True)
