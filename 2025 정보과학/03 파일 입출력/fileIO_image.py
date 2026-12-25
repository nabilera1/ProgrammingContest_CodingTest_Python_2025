"""이미지 파일을 직접 그려 저장하고, 다시 열어 정보 보기 (pip install pillow)"""

from pathlib import Path

from PIL import Image, ImageDraw

path = Path(__file__).with_name("sample_image.png")         # 어느 폴더에서 실행해도 이 파일 옆에 저장된다

# 1) 그림을 그려 저장한다
img = Image.new("RGB", (320, 200), "#dff1ff")               # 가로 320, 세로 200, 하늘색 바탕
draw = ImageDraw.Draw(img)
draw.rectangle((0, 150, 320, 200), fill="#7cc36b")          # 풀밭: 왼쪽 위와 오른쪽 아래 좌표
draw.ellipse((240, 20, 290, 70), fill="#ffc83d")            # 해
draw.polygon([(60, 150), (110, 70), (160, 150)], fill="#e4572e")    # 텐트
img.save(path)

# 2) 다시 열어 정보를 본다
with Image.open(path) as opened:
    print(opened.format, opened.size, opened.mode)          # PNG (320, 200) RGB
    print("해의 색:", opened.getpixel((265, 45)))           # 빨강, 초록, 파랑의 세기 (0~255)

# 3) 화면에 보여 준다. 그림을 볼 수 있는 컴퓨터에서 앞의 #을 지우고 실행하세요
# img.show()
