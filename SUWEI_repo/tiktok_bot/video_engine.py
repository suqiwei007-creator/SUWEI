import os
import logging
from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
from typing import List

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TikTokVideoEngine:
    """
    TikTok 短视频自动化处理引擎
    负责：比例转换、字幕叠加、基础剪辑
    """
    def __init__(self, output_dir: str):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def process_video(self, input_path: str, output_name: str, captions: List[dict]):
        """
        处理一个视频文件：
        - 自动确保 9:16 比例
        - 叠加传入的 captions（包含文字和时间戳）
        """
        logging.info(f"开始处理视频: {input_path}")
        
        clip = VideoFileClip(input_path)
        
        # 简单的比例处理：如果不是 9:16，则进行裁剪/缩放
        w, h = clip.size
        target_ratio = 9/16
        if w/h > target_ratio:
            new_w = h * target_ratio
            clip = clip.crop(x_center=w/2, width=new_w)

        # 叠加字幕层
        video_clips = [clip]
        for i, cap in enumerate(captions):
            # 注意：TextClip 需要系统安装了 ImageMagick
            txt_clip = TextClip(
                cap['text'],
                fontsize=70,
                color='white',
                method='caption',
                size=(clip.w*0.8, None)
            ).set_duration(cap['duration']).set_position('center')
            
            # 在对应时间点加入字幕
            video_clips.append(txt_clip.set_start(cap['start']))

        final_video = CompositeVideoClip(video_clips)
        output_path = os.path.join(self.output_dir, output_name)
        
        final_video.write_videofile(output_path, fps=30, codec="libx264", audio_codec="aac")
        logging.info(f"处理完成: {output_path}")
        clip.close()

