import argparse
import time
import sys
import os
from video_engine import TikTokVideoEngine
from live_manager import TikTokLiveManager

def main():
    parser = argparse.ArgumentParser(description="TikTok Full-Auto Agent")
    parser.add_argument("--mode", choices=["video", "live"], required=True, help="Choose the operation mode.")
    args = parser.parse_args()

    if args.mode == "video":
        print("--- 进入短视频生产模式 ---")
        engine = TikTokVideoEngine(output_dir="./output_videos")
        # 示例任务：处理一个文件
        # 在实际应用中，这里会循环处理 input_folder 里的所有文件
        sample_captions = [
            {"start": 0, "duration": 2, "text": "欢迎来到我的全自动直播间"},
            {"start": 2, "duration": 3, "text": "今天我们要聊聊 AI 技术"}
        ]
        # 假设用户有一个 test_video.mp4
        if os.path.exists("test_video.mp4"):
            engine.process_video("test_video.mp4", "tiktok_output.mp4", sample_captions)
        else:
            print("未发现 test_video.mp4，请放入当前目录或修改路径。")

    elif args.mode == "live":
        print("--- 进入直播互动模式 ---")
        manager = TikTokLiveManager()
        manager.start_engine()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            manager.stop()
            print("系统已关闭。")

if __name__ == "__main__":
    main()
