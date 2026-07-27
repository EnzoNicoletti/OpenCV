"""
Configurações gerais da aplicação.
"""

# Tipo da câmera:
# webcam -> Webcam integrada
# usb    -> DroidCam via USB
# wifi   -> DroidCam via Wi-Fi

CAMERA_MODE = "usb"

CAMERA_SOURCES = {
    "webcam": 0,
    "usb": 1,
    "wifi": "http://192.168.1.10:4747/video"
}

CAMERA_SOURCE = CAMERA_SOURCES[CAMERA_MODE]

# Resolução utilizada durante o processamento.
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# Nome da janela do OpenCV.
WINDOW_NAME = "PeopleDetectionAI"

# Texto exibido na tela.
HUD_TEXT = "PeopleDetectionAI - Camera Online"