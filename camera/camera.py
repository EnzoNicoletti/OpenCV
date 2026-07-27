import cv2

from config import CAMERA_SOURCE


class Camera:
    """
    Responsável por gerenciar a captura de vídeo.
    """

    def __init__(self) -> None:
        self.cap = cv2.VideoCapture(CAMERA_SOURCE)

        if not self.cap.isOpened():
            raise RuntimeError(
                f"Não foi possível abrir a câmera: {CAMERA_SOURCE}"
            )

    def read(self) -> tuple[bool, cv2.typing.MatLike]:
        """
        Lê um frame da câmera.
        """
        return self.cap.read()

    def release(self) -> None:
        """
        Libera os recursos da câmera.
        """
        self.cap.release()