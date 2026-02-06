# API configuration - 从环境变量读取火山引擎API密钥
VOLCENGINE_API_KEY = os.environ.get("ARK_API_KEY", "test_key_for_local_testing")

# 注意：ARK_API_KEY为测试值时，实际调用会失败，仅用于本地测试MCP服务可用性
