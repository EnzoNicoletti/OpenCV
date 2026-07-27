import cv2
from camera.camera import Camera

from config import (
    FRAME_WIDTH,
    FRAME_HEIGHT,
    WINDOW_NAME,
    HUD_TEXT,
)


def main():
    # --- 01. CAPTURA ---
    print("[INFO] Inicializando a captura da câmera...")

    try:
        camera = Camera()
    except RuntimeError as error:
        print(f"[ERRO] {error}")
        return

    print("[INFO] Câmera conectada com sucesso!")
    print("[INFO] Pressione a tecla 'q' na janela de vídeo para encerrar.")

    # --- 02. PROCESSAMENTO (LOOP EM TEMPO REAL) ---
    while True:
        # Captura frame a frame
        ret, frame = camera.read()
        
        # Se falhar ao ler o frame (instabilidade de rede, por exemplo)
        if not ret:
            print("[AVISO] Frame perdido. Tentando restabelecer conexão...")
            continue

        # [PROCESSAMENTO 1] Redimensionamento (Essencial para otimizar pipelines de IA)
        # Reduzir a resolução evita gargalos de processamento de rede/CPU
        frame_resized = cv2.resize(
            frame,
            (FRAME_WIDTH, FRAME_HEIGHT)
        )

        # [PROCESSAMENTO 2] Conversão de Espaço de Cores
        # Convertendo para escala de cinza (comum para detecção de bordas/faces)
        gray_frame = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2GRAY)
        
        # Para fins de exibição lado a lado ou desenho de overlays, podemos reconverter para BGR
        processed_frame = cv2.cvtColor(gray_frame, cv2.COLOR_GRAY2BGR)

        # Adicionando um feedback visual simples na tela (HUD)
        cv2.putText(
            processed_frame, 
            HUD_TEXT,
            (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.6, 
            (0, 255, 0), 
            2
        )

        # --- 03. EXIBIÇÃO ---
        # Renderiza o resultado processado em uma janela interativa
        cv2.imshow(
            WINDOW_NAME,
            processed_frame
        )

        # Condição de saída: Se o usuário pressionar a tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # --- FINALIZAÇÃO E LIMPEZA ---
    # Libera o hardware da câmera e fecha as janelas criadas
    print("[INFO] Finalizando a aplicação e liberando recursos...")
    camera.release()
    cv2.destroyAllWindows()
    print("[INFO] Concluído com sucesso!")

if __name__ == "__main__":
    main()