from utils import capture_bg, read_camera_stream

url = "http://172.18.3.205:4747/video"

# capture the bg image (intial frame)
capture_bg(url, output_path='captured_image.jpg')

# start the camera stream and apply the invisible cloak effect
read_camera_stream(url, bg_path='captured_image.jpg')
