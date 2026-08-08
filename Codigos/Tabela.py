import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile

def analisar_audio_tabela(caminho_arquivo, nota, f_teorica, instrumento):
    # 1. Leitura e preparação
    fs, dados = wavfile.read(caminho_arquivo)
    if len(dados.shape) > 1:
        dados = dados[:, 0]
        
    max_val = np.max(np.abs(dados))
    if max_val > 0:
        dados = dados / max_val
        
    N = len(dados)
    
    # 2. Janelamento e FFT
    janela = np.hanning(N)
    fft_spectrum = np.fft.rfft(dados * janela)
    freqs = np.fft.rfftfreq(N, d=1/fs)
    
    # 3. Identificação da Frequência Fundamental (f0)
    pico_idx = np.argmax(np.abs(fft_spectrum))
    f_obtida = freqs[pico_idx]
    
    # 4. Cálculo do Erro Relativo (%)
    erro_relativo = (abs(f_obtida - f_teorica) / f_teorica) * 100
    
    # Exibe a linha formatada para a Tabela 2
    print(f"Nota: {nota} | Teórica: {f_teorica:.2f} Hz | Obtida: {f_obtida:.2f} Hz | Erro: {erro_relativo:.2f}% | Inst: {instrumento}")
    
    return {
        "nota": nota,
        "f_teorica": f_teorica,
        "f_obtida": f_obtida,
        "erro_%": erro_relativo,
        "instrumento": instrumento
    }

# EXECUÇÃO DAS ANÁLISES PARA A TABELA 2

if __name__ == "__main__":
    print("=" * 80)
    print("RESULTADOS DA ANÁLISE ESPECTRAL (TABELA 2)")
    print("=" * 80)
    
    # 1. Diapasão (A4)
    analisar_audio_tabela('diapasao_A4.wav', nota='A4 (Lá4)', f_teorica=440.00, instrumento='Diapasão Onda Senoidal')
    
    # 2. Piano Digital (C4)
    analisar_audio_tabela('piano_C4.wav', nota='C4 (Dó4)', f_teorica=261.63, instrumento='Piano Digital')
    
    # 3. Violão Náilon (E2)
    analisar_audio_tabela('violao_E2.wav', nota='E2 (Mi2)', f_teorica=82.41, instrumento='Violão Náilon')
    
    # 4. Flauta Doce (G4)
    analisar_audio_tabela('flauta_G4.wav', nota='G4 (Sol4)', f_teorica=392.00, instrumento='Flauta Doce')
    
    print("=" * 80)