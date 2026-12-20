"""Kiểm tra bản xuất Sau cơn mưa bằng Python chuẩn và FFmpeg."""
from fractions import Fraction
import json
import math
from pathlib import Path
import re
import subprocess


MOVIE = Path(__file__).resolve().parents[2] / "out/rain/sau-con-mua.mp4"
CUTS = (96, 192, 282, 384)  # Khung đầu của mỗi cảnh mới, tính từ 0.


def require(condition, message):
    if not condition:
        raise SystemExit("Không đạt — " + message)


def check_timing(movie):
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "stream:packet=stream_index,pts:format=duration", "-of", "json", movie,
    ]))
    video, audio = data["streams"]
    require((video["codec_name"], video["width"], video["height"], video["pix_fmt"])
            == ("h264", 1920, 1080, "yuv420p"), "sai định dạng hình")
    require(all(video.get(k) == "bt709" for k in ("color_space", "color_transfer", "color_primaries")),
            "thiếu nhãn màu BT.709")
    require((audio["codec_name"], audio["sample_rate"], audio["channels"], audio.get("channel_layout"))
            == ("aac", "48000", 2, "stereo"), "sai định dạng tiếng")
    require(all(Fraction(s["duration"]) == 20 for s in (video, audio, data["format"]))
            and Fraction(audio["start_time"]) == 0, "sai thời lượng hoặc mốc bắt đầu âm thanh")
    ticks = sorted(int(p["pts"]) for p in data["packets"] if p["stream_index"] == video["index"])
    step = Fraction(video["time_base"])
    require(len(ticks) == 480 and Fraction(video["avg_frame_rate"]) == 24
            and all(t * step * 24 == i for i, t in enumerate(ticks)), "sai số khung hoặc nhịp 24 fps")


def review_frames(raw):
    size = 96 * 54
    require(len(raw) == 480 * size, "giải mã không đủ 480 khung")
    frames = [raw[i:i + size] for i in range(0, len(raw), size)]
    print("Đã giải mã 480 khung H.264 1920×1080 BT.709, 24 fps, 20 giây.")
    # So độ sáng trung bình từng điểm ảnh, bỏ hai đoạn mờ dần khi xếp hạng.
    delta = {i: sum(abs(x - y) for x, y in zip(a, b)) / size
             for i, (a, b) in enumerate(zip(frames, frames[1:]), 1)}
    strongest = sorted(sorted(range(13, 465), key=delta.get, reverse=True)[:4])
    print("Chênh lệch sáng ở điểm cắt (thang 0–255) —",
          ", ".join(f"f{i} = {delta[i]:.2f}" for i in CUTS))
    if strongest != list(CUTS):
        print("Cần xem lại bốn thay đổi mạnh nhất ở các khung", strongest)
    repeated = [i for i in delta if delta[i] == 0]
    if repeated:
        print(f"Có {len(repeated)} khung thu nhỏ trùng khung trước, bắt đầu tại f{repeated[0]}.")
    if sum(frames[0]) >= sum(frames[12]) or sum(frames[-1]) >= sum(frames[464]):
        print("Cần xem lại độ sáng ở đoạn mở và kết.")


def review_audio(log):
    loudness = re.search(r"I:\s+([-+.\d]+|-?inf) LUFS", log)
    peak = re.search(r"Peak:\s+([-+.\d]+|-?inf) dBFS", log)
    require(loudness and peak, "không đọc được số đo EBU R128")
    level, maximum = float(loudness[1]), float(peak[1])
    require(math.isfinite(maximum), "không có tín hiệu âm thanh")
    print(f"AAC stereo 48 kHz đạt {level:.1f} LUFS, đỉnh thực {maximum:.1f} dBTP.")
    if maximum >= 0 or not math.isfinite(level):
        print("Cần nghe lại và kiểm tra mức âm thanh.")


if __name__ == "__main__":
    require(MOVIE.is_file(), f"chưa có {MOVIE.name}")
    check_timing(MOVIE)
    result = subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", "-threads", "2", "-i", MOVIE,
        "-map", "0:v:0", "-vf", "scale=96:54", "-pix_fmt", "gray", "-fps_mode", "passthrough",
        "-f", "rawvideo", "pipe:1", "-map", "0:a:0", "-af", "ebur128=peak=true:framelog=verbose",
        "-f", "null", "-",
    ], capture_output=True)
    log = result.stderr.decode(errors="replace")
    require(result.returncode == 0, "lỗi giải mã\n" + log[-1200:])
    review_frames(result.stdout)
    review_audio(log)
