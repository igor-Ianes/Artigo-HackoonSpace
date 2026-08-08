import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

# 1. DEFINIÇÃO DA FUNÇÃO
def analisar_audio_fft(caminho_arquivo):
    # Leitura do Arquivo WAV (Mono)
    fs, dados = wavfile.read(caminho_arquivo)
    
    # Se for estéreo, converte para mono pegando o primeiro canal
    if len(dados.shape) > 1:
        dados = dados[:, 0]
        
    # Normalização dos dados de áudio
    dados = dados / np.max(np.abs(dados))
    N = len(dados)
    
    # Aplicação da Janela de Hann e FFT
    janela = np.hanning(N)
    sinal_enjanelado = dados * janela
    fft_spectrum = np.fft.rfft(sinal_enjanelado)
    freqs = np.fft.rfftfreq(N, d=1/fs)
    
    # Módulo em Magnitude Relativa e conversão para dB
    magnitude = np.abs(fft_spectrum)
    magnitude_db = 20 * np.log10(magnitude + 1e-12)
    
    # Identificação do Pico Dominante (f0)
    pico_idx = np.argmax(magnitude)
    f0 = freqs[pico_idx]
    
    print(f"Taxa de Amostragem: {fs} Hz")
    print(f"Número de Amostras: {N}")
    print(f"Frequência Dominante Detectada (f0): {f0:.2f} Hz")
    
    # Plotagem dos Gráficos
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
    
    # Domínio do Tempo
    tempo = np.linspace(0, N/fs, N)
    ax1.plot(tempo, dados, color='b', alpha=0.7)
    ax1.set_title("Sinal no Domínio do Tempo")
    ax1.set_xlabel("Tempo (s)")
    ax1.set_ylabel("Amplitude Normalizada")
    ax1.grid(True)
    
    # Domínio da Frequência
    ax2.plot(freqs, magnitude_db, color='r')
    ax2.set_title("Espectro de Frequências (FFT)")
    ax2.set_xlabel("Frequência (Hz)")
    ax2.set_ylabel("Magnitude (dB)")
    ax2.set_xlim(0, 4000)
    ax2.axvline(f0, color='k', linestyle='--', label=f'f0 = {f0:.2f} Hz')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()

# 2. EXECUÇÃO
if __name__ == "__main__":
    # Gera um arquivo WAV de teste temporário (Nota Lá de 440 Hz por 2 segundos)
    fs = 44100
    t = np.linspace(0, 2, fs * 2, endpoint=False)
    sinal_teste = np.sin(2 * np.pi * 440 * t)
    
    caminho_teste = "teste_440hz.wav"
    wavfile.write(caminho_teste, fs, (sinal_teste * 32767).astype(np.int16))
    
    # Executa a função analisando o áudio gerado
    analisar_audio_fft(caminho_teste)