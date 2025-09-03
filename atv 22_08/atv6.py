import cv2

# Caminho completo do vídeo
VIDEO_PATH = r"atv6\race.mp4"

# Criar o rastreador CSRT (necessita opencv-contrib-python)
tracker = cv2.TrackerCSRT_create()

# Abrir o vídeo
video = cv2.VideoCapture(VIDEO_PATH)

# Ler o primeiro frame
ok, frame = video.read()
if not ok:
    print("Erro ao abrir o vídeo.")
    exit()

# Selecionar ROI manualmente
bbox = cv2.selectROI("Selecione o objeto", frame, fromCenter=False, showCrosshair=True)
cv2.destroyWindow("Selecione o objeto")

# Inicializar o rastreador com o primeiro frame e ROI selecionada
ok = tracker.init(frame, bbox)

# Loop principal
while True:
    ok, frame = video.read()
    if not ok:
        break

    # Atualizar rastreamento
    ok, bbox = tracker.update(frame)

    if ok:
        # Se rastreamento ok, desenha retângulo
        x, y, w, h = [int(v) for v in bbox]
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    else:
        # Se falhar, exibe 'Error'
        cv2.putText(frame, 'Error', (100, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    # Mostrar o frame
    cv2.imshow('Tracking', frame)

    # Pressione ESC para sair
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Finalizar
video.release()
cv2.destroyAllWindows()
