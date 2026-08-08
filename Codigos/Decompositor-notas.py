import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

def analisar_audio_fft(caminho_arquivo):
    # 1. Leitura do Arquivo WAV (Mono)
    fs, dados = wavfile.read(caminho_arquivo)
    
    # Se for estéreo, converte para mono pegando o primeiro canal
    if len(dados.shape) > 1:
        dados = dados[:, 0]
        
    # Normalização dos dados de áudio
    dados = dados / np.max(np.abs(dados))
    N = len(dados)
    
    # 2. Aplicação da Janela de Hann e FFT
    janela = np.hanning(N)
    sinal_enjanelado = dados * janela
    fft_spectrum = np.fft.rfft(sinal_enjanelado)
    freqs = np.fft.rfftfreq(N, d=1/fs)
    
    # Módulo em Magnitude Relativa e conversão para dB
    magnitude = np.abs(fft_spectrum)
    magnitude_db = 20 * np.log10(magnitude + 1e-12)
    
    # 3. Identificação do Pico Dominante (Frequência Fundamental - f0)
    pico_idx = np.argmax(magnitude)
    f0 = freqs[pico_idx]
    
    print(f"Taxa de Amostragem: {fs} Hz")
    print(f"Número de Amostras: {N}")
    print(f"Frequência Dominante Detectada (f0): {f0:.2f} Hz")
    
    # 4. Plotagem dos Gráficos
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
    
    # Gráfico no Domínio do Tempo
    tempo = np.linspace(0, N/fs, N)
    ax1.plot(tempo, dados, color='b', alpha=0.7)
    ax1.set_title("Sinal no Domínio do Tempo")
    ax1.set_xlabel("Tempo (s)")
    ax1.set_ylabel("Amplitude Normalizada")
    ax1.grid(True)
    
    # Gráfico no Domínio da Frequência
    ax2.plot(freqs, magnitude_db, color='r')
    ax2.set_title("Espectro de Frequências (FFT)")
    ax2.set_xlabel("Frequência (Hz)")
    ax2.set_ylabel("Magnitude (dB)")
    ax2.set_xlim(0, 4000) # Foco na faixa audível principal
    ax2.axvline(f0, color='k', linestyle='--', label=f'f0 = {f0:.2f} Hz')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.show()

