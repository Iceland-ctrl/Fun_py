import os
import sys
import time
import subprocess
import platform


def clear_screen():
    """清屏函数"""
    os.system('cls' if platform.system() == 'Windows' else 'clear')


def display_message(message, delay=3):
    """显示消息并等待"""
    print(message)
    time.sleep(delay)


def shutdown_system(seconds=60):
    """执行关机命令"""
    system = platform.system()

    if system == 'Windows':
        subprocess.run(f"shutdown -s -t {seconds}", shell=True)
    elif system == 'Linux' or system == 'Darwin':  # Darwin是macOS
        subprocess.run(f"sudo shutdown -h +{seconds // 60}", shell=True)
    else:
        print("不支持的操作系统")
        return False
    return True


def cancel_shutdown():
    """取消关机命令"""
    system = platform.system()

    if system == 'Windows':
        subprocess.run("shutdown -a", shell=True)
    elif system == 'Linux' or system == 'Darwin':
        subprocess.run("sudo shutdown -c", shell=True)
    else:
        print("不支持的操作系统")
        return False
    return True


def main():
    """主函数"""

    # 清屏
    clear_screen()

    # 温馨提示
    display_message("温馨提示", 3)

    # 显示关机警告
    display_message("你的电脑遇到了一些问题并将在1分钟内关机", 3)

    display_message("请及时保存你的工作", 0)

    # 执行关机命令
    if not shutdown_system(60):
        print("程序无法执行，请检查权限")
        return 1

    time.sleep(3)

    # 提示输入
    print("\n" + "=" * 50)
    print("亦或者请输入：我是猪")
    print("=" * 50 + "\n")

    try:
        user_input = input("请输入: ").strip()

        # 检查输入
        if user_input == "我是猪":
            # 取消关机
            cancel_shutdown()
            print("\n✓ 嗯~")
            time.sleep(3)
        else:
            print("\n✗ 时间可是要不够了")
            time.sleep(2)

    except KeyboardInterrupt:
        print("\n\n程序被中断")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())