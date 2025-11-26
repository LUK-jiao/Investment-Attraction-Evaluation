# 招商引资项目评估系统 - 测试文档

## 测试套件概述

本测试套件为招商引资项目评估系统提供全面的测试覆盖，包括单元测试、集成测试和数据库测试。

## 测试文件结构

```
test/
├── __init__.py                 # 测试包初始化
├── test_evaluation_model.py    # 核心评估模型单元测试
├── test_flask_app.py          # Flask应用API测试
├── test_database.py           # 数据库操作测试
├── test_integration.py        # 集成测试
├── run_tests.py              # 测试运行脚本
└── README.md                 # 本文档
```

## 运行测试

### 运行所有测试

```bash
# 方法1: 使用测试脚本
python test/run_tests.py

# 方法2: 使用unittest
python -m unittest discover test

# 方法3: 使用pytest (需要安装pytest)
pytest test/
```

### 运行单个测试文件

```bash
python -m unittest test.test_evaluation_model
python -m unittest test.test_flask_app
python -m unittest test.test_database
python -m unittest test.test_integration
```

### 运行特定测试类或方法

```bash
# 运行特定测试类
python -m unittest test.test_evaluation_model.TestInvestmentEvaluationModel

# 运行特定测试方法
python -m unittest test.test_evaluation_model.TestInvestmentEvaluationModel.test_initialization
```

## 测试覆盖范围

### 1. test_evaluation_model.py - 核心评估模型测试

测试核心的InvestmentEvaluationModel类功能：

- ✓ 模型初始化
- ✓ 维度权重验证
- ✓ 指标权重验证
- ✓ 维度得分计算
- ✓ 总分计算
- ✓ 评级判定 (A+, A, B, C, D)
- ✓ C1/C2特殊指标计算
- ✓ 报告生成
- ✓ 真实场景模拟

**测试用例数**: 20+

### 2. test_flask_app.py - Flask应用测试

测试Web应用的所有路由和功能：

- ✓ 首页访问
- ✓ 企业信息录入 (GET/POST)
- ✓ 一票否决检查 (GET/POST)
- ✓ 指标评估 (GET/POST)
- ✓ 结果页面展示
- ✓ 评估列表查看
- ✓ 评估详情查看
- ✓ 会话管理

**测试用例数**: 15+

### 3. test_database.py - 数据库测试

测试所有数据库操作功能：

- ✓ 数据库初始化
- ✓ 评估记录保存
- ✓ 记录查询 (全部/搜索)
- ✓ 单条记录获取
- ✓ 记录删除
- ✓ 字段完整性验证
- ✓ 一票否决记录处理

**测试用例数**: 10+

### 4. test_integration.py - 集成测试

测试完整的业务流程：

- ✓ 优秀项目完整评估流程
- ✓ 触发一票否决流程
- ✓ 普通项目评估流程
- ✓ C1/C2特殊输入流程
- ✓ 列表查看和搜索流程

**测试用例数**: 5+

## 测试数据说明

所有测试使用临时数据库，测试完成后自动清理，不会影响实际数据。

### 测试企业数据示例

```python
company_data = {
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
```

## 测试最佳实践

1. **独立性**: 每个测试相互独立，使用setUp和tearDown确保测试环境隔离
2. **可重复性**: 测试可以重复运行，结果一致
3. **完整性**: 覆盖正常流程和异常情况
4. **真实性**: 使用真实的业务场景数据

## 持续集成

可以将测试集成到CI/CD流程中：

```yaml
# .github/workflows/test.yml 示例
name: Run Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.8'
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Run tests
        run: python test/run_tests.py
```

## 测试报告

运行测试后会显示详细的测试结果：

```
test_calculate_dimension_score_all_perfect ... ok
test_calculate_total_score_all_perfect ... ok
test_get_rating_A_plus ... ok
...
----------------------------------------------------------------------
Ran 50 tests in 2.345s

OK
```

## 故障排查

### 常见问题

1. **ImportError**: 确保从项目根目录运行测试
2. **数据库锁定**: 确保没有其他进程占用数据库
3. **端口占用**: Flask测试使用测试客户端，不占用实际端口

### 调试技巧

```python
# 在测试中添加调试输出
def test_something(self):
    print(f"Debug: {some_variable}")
    self.assertEqual(expected, actual)
```

## 扩展测试

如需添加新的测试：

1. 在相应的测试文件中添加测试方法
2. 方法名以`test_`开头
3. 使用`self.assert*`方法进行断言
4. 添加必要的注释说明

```python
def test_new_feature(self):
    """测试新功能的描述"""
    # 准备测试数据
    # 执行操作
    # 验证结果
    self.assertEqual(expected, actual)
```

## 贡献指南

欢迎提交新的测试用例或改进现有测试！
