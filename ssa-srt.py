import re
import os
import glob

def ssa_time_to_srt(time_str):
    """
    SSA时间 -> SRT时间
    例: 0:01:02.34 -> 00:01:02,340
    """
    h, m, s = time_str.split(':')
    s, cs = s.split('.')
    
    ms = int(cs) * 10  # centiseconds → milliseconds
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{ms:03d}"


def clean_text(text):
    """
    清理SSA样式标签
    """
    # 去除 {xxx} 标签
    text = re.sub(r'\{.*?\}', '', text)
    
    # 替换换行符
    text = text.replace(r'\N', '\n')
    
    return text.strip()


def ssa_to_srt(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    subtitles = []
    
    for line in lines:
        if line.startswith("Dialogue:"):
            # 拆分最多9次，后面全部作为文本
            parts = line.strip().split(',', 9)
            
            if len(parts) < 10:
                continue
            
            start_time = parts[1]
            end_time = parts[2]
            text = parts[9]

            start_srt = ssa_time_to_srt(start_time)
            end_srt = ssa_time_to_srt(end_time)
            text = clean_text(text)

            subtitles.append((start_srt, end_srt, text))

    # 写入SRT
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, (start, end, text) in enumerate(subtitles, 1):
            f.write(f"{i}\n")
            f.write(f"{start} --> {end}\n")
            f.write(f"{text}\n\n")


# ===== 使用示例 =====
if __name__ == "__main__":

    files = glob.glob("E:\影音图像\FSF\*.ssa")
    
    for file in files:
        dir = file.split("S3")[0] + '-srt'
        os.makedirs(dir, exist_ok = True)
        output_path = dir +'\\' + file.split("\\")[-1].split(".")[0] + '.srt'
        ssa_to_srt(file, output_path)
        print(output_path,"转换完成！")
