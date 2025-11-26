class MetricCalculator:
    def __init__(self):
        self.results = []
    
    def calculate_mean(self, data):
        """计算数据的算术平均值"""
        if not data:
            return 0.0 ## 空列表返回0.0而不是抛出异常
        return sum(data) / len(data)
    
    def calculate_accuracy(self, y_true, y_pred):
        """计算分类准确率"""
        if len(y_true) != len(y_pred):
            raise ValueError("真实标签和预测标签的长度必须相同")
        if len(y_true) == 0:  # 新增：处理空列表情况
            return 1.0  # 空列表时准确率定义为1.0
        correct = sum(1 for t, p in zip(y_true, y_pred) if t == p)
        return correct / len(y_true)
    
    def add_metric(self, name, value):
        """添加指标结果到结果列表"""
        if not isinstance(name, str):
            raise TypeError("指标名称必须是字符串类型")
        if not isinstance(value, (int, float)):
            raise TypeError("指标值必须是数值类型")
        self.results.append((name, value))
    
    def get_results(self):
        """获取所有存储的指标结果"""
        return self.results.copy()  # 返回副本以避免外部修改

    def clear_results(self):
        """清空所有存储的结果"""
        self.results.clear()
