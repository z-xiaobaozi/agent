import pkgutil
import importlib.util
import os

print("=== 检查 unstructured 安装情况 ===")

# 1. 检查 sys.modules 里的实际路径
try:
    import unstructured
    print(f"导入的 unstructured 路径: {unstructured.__file__}")
    version = getattr(unstructured, "__version__", "未知（旧版本可能没有 __version__）")
    print(f"unstructured 版本: {version}")
except ImportError:
    print("未找到 unstructured 模块")

print("\n=== site-packages 搜索结果 ===")

# 2. 搜索 site-packages 目录下的所有 unstructured 包
for finder, name, ispkg in pkgutil.iter_modules():
    if "unstructured" in name:
        spec = importlib.util.find_spec(name)
        if spec and spec.origin:
            print(f"{name} -> {os.path.dirname(spec.origin)}")
