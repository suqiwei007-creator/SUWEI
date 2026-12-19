import threading
import queue
import time
import random
import logging
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(threadName)s] %(message)s')

class LiveDataProcessor:
    """
    负责实时数据的处理逻辑。
    支持并发接收和分析数据。
    """
    def __init__(self):
        self.data_queue = queue.Queue()
        self.is_running = True
        self.metrics = {"total_comments": 0, "positive_sentiment": 0}

    def start_processing(self):
        """启动后台处理线程"""
        self.thread = threading.Thread(target=self._process_loop, name="ProcessorThread")
        self.thread.daemon = True
        self.thread.start()
        logging.info("数据处理线程已启动。")

    def _process_loop(self):
        """从队列中获取数据并进行分析"""
        while self.is_running:
            try:
                # 设置超时防止阻塞死循环
                data = self.data_queue.get(timeout=1)
                self._analyze(data)
                self.data_queue.task_done()
            except queue.Empty:
                continue

    def _analyze(self, data):
        """核心分析逻辑：例如情绪评分"""
        content = data.get("content", "")
        sentiment = "positive" if "赞" in content or "好" in content else "neutral"
        
        self.metrics["total_comments"] += 1
        if sentiment == "positive":
            self.metrics["positive_sentiment"] += 1
            
        logging.info(f"分析完成 | 内容: {content} | 情绪: {sentiment} | 当前总计: {self.metrics['total_comments']}")

    def push_data(self, content: str):
        """将新数据推入处理队列"""
        self.data_queue.put({"content": content, "timestamp": datetime.now()})

    def stop(self):
        self.is_running = False
        logging.info("数据处理已停止。")

