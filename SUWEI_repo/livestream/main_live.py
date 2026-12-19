import time
import random
import threading
from stream_processor import LiveDataProcessor

def simulate_live_stream():
    """
    模拟直播间实时弹幕流。
    在实际应用中，这里会替换为 WebSocket 监听或 API 拉取。
    """
    messages = [
        "太棒了！", "求带", "这个怎么做的？", 
        "很有意思", "支持一下", "求求了", "好强"
    ]
    
    processor = LiveDataProcessor()
    processor.start_processing()

    print("--- 自动化直播系统已启动 ---")
    print("正在监控实时数据流...")

    try:
        # 模拟持续运行 30 秒
        for _ in range(15):
            msg = random.choice(messages)
            processor.push_data(msg)
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        processor.stop()
        print("--- 直播系统已关闭 ---")

if __name__ == "__main__":
    simulate_live_stream()
