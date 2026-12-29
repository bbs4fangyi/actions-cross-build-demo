"""跨平台演示小程序：打印系统信息，可被 PyInstaller 打包成各平台可执行文件。"""
import platform
import sys


def self_test():
    assert platform.system() in ("Linux", "Windows", "Darwin"), "未知操作系统"
    assert sys.version_info >= (3, 8), "Python 版本过低"
    print("[OK] 自测通过")


def main():
    print("=" * 40)
    print("跨平台构建演示 - 由 GitHub Actions 自动编译")
    print("=" * 40)
    print(f"操作系统 : {platform.system()} {platform.release()}")
    print(f"机器架构 : {platform.machine()}")
    print(f"Python   : {platform.python_version()}")
    print("=" * 40)
    if "--self-test" in sys.argv:
        self_test()


if __name__ == "__main__":
    main()
