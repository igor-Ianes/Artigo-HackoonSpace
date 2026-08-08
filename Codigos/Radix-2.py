import numpy as np

def fft_radix2_iterativa(x):
    """
    Calcula a Transformada Rápida de Fourier (FFT) Radix-2 1D 
    para uma sequência de entrada x de tamanho N = 2^m.
    """
    x = np.asarray(x, dtype=complex)
    N = len(x)
    
    # 1. Validação do tamanho da entrada (N deve ser potência de 2)
    if (N & (N - 1)) != 0:
        raise ValueError("O tamanho da entrada N deve ser uma potência exata de 2.")
        
    # 2. Permutação por Reversão de Bits (Bit-Reversal)
    bits = int(np.log2(N))
    j = 0
    for i in range(1, N):
        bit = N >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            x[i], x[j] = x[j], x[i]
            
    # 3. Estágios do Algoritmo Borboleta (Butterfly Processing)
    tamanho_bloco = 2
    while tamanho_bloco <= N:
        metade = tamanho_bloco // 2
        
        # Fator de rotação fundamental (Twiddle Factor) do bloco
        w_bloco = np.exp(-2j * np.pi / tamanho_bloco)
        
        for k in range(0, N, tamanho_bloco):
            w = 1.0 + 0.0j
            for m in range(metade):
                u = x[k + m]
                v = x[k + m + metade] * w
                
                # Operação Borboleta in-place
                x[k + m] = u + v
                x[k + m + metade] = u - v
                
                w *= w_bloco
                
        tamanho_bloco *= 2
        
    return x

