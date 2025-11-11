import yt_dlp
import cv2
import os

youtube_url = "https://www.youtube.com/watch?v=fUR5ks-t9TI"

ydl_opts = {
    'format': 'bestvideo',
    'outtmpl': 'video.mp4',
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([youtube_url])

print("Վիդեոն ներբեռնված է՝ video.mp4")

os.makedirs("frames", exist_ok=True)

video = cv2.VideoCapture("video.mp4")
fps_video = video.get(cv2.CAP_PROP_FPS)
frame_count = 0
saved_count = 0

while True:
    ret, frame = video.read()
    if not ret:
        break

    if int(frame_count % fps_video) == 0:
        cv2.imwrite(f"frames/frame_{saved_count:04d}.jpg", frame)
        saved_count += 1

    frame_count += 1

video.release()
print(f"Արտահանված է {saved_count} frame 1 fps հաճախությամբ, պահված է 'frames/' թղթապանակում։")
