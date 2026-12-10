# 这是一个模拟的合同列表
contracts = [
    {"id": 1, "title": "场地借用协议", "party_a": "动漫社", "status": "已归档"},
    {"id": 2, "title": "赞助合作合同", "party_a": "外联部", "status": "审批中"},
    {"id": 3, "title": "设备采购合同", "party_a": "技术部", "status": "草稿"}
]

# 遍历打印每一个合同
for c in contracts:
    print(f"合同编号: {c['id']} | 标题: {c['title']} | 状态: {c['status']}")