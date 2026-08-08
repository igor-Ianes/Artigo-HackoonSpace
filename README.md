# Como os computadores "ouvem" a música: Aplicação da Transformada de Fourier na Análise de Áudio Digital 

## Intrudução

A música está presente no cotidiano de milhões de pessoas e, com o avanço da tecnologia, passou a ser analisada, processada e reproduzida por sistemas computacionais de maneira cada vez mais sofisticada. Aplicações como serviços de streaming, afinadores digitais, assistentes virtuais, softwares de edição de áudio e sistemas de reconhecimento de músicas demonstram que computadores são capazes de interpretar informações sonoras com grande precisão. Embora essas aplicações pareçam muito distintas entre si, todas compartilham um mesmo desafio: transformar um sinal de áudio em informações que possam ser compreendidas e processadas por um computador.

Diferentemente dos seres humanos, que percebem naturalmente características como notas musicais, timbre e intensidade sonora, os computadores recebem apenas uma sequência de valores numéricos obtidos pela digitalização do som. A partir desses dados, torna-se necessário utilizar técnicas capazes de identificar quais frequências compõem o sinal analisado, permitindo reconhecer padrões, separar componentes sonoros e extrair informações relevantes.

Nesse contexto, a Transformada de Fourier destaca-se como uma das ferramentas matemáticas mais importantes do Processamento Digital de Sinais (PDS). Seu princípio consiste em converter um sinal representado no domínio do tempo para o domínio da frequência, possibilitando identificar os diferentes componentes espectrais presentes em um áudio. Essa abordagem constitui a base de inúmeras aplicações modernas, incluindo equalizadores, afinadores eletrônicos, sistemas de reconhecimento de voz, compressão de áudio em formatos como MP3 e serviços de identificação musical.

Diante desse cenário, este artigo tem como objetivo apresentar os fundamentos da Transformada de Fourier aplicados à análise de áudio digital, estabelecendo a relação entre conceitos de processamento de sinais e aplicações musicais. Inicialmente, são discutidos os princípios físicos do som, sua representação digital e os fundamentos da Transformada de Fourier e da Transformada Rápida de Fourier (FFT). Em seguida, na segunda etapa do trabalho, será apresentada uma implementação computacional capaz de analisar arquivos de áudio e identificar suas frequências predominantes, demonstrando, na prática, como computadores podem "ouvir" e interpretar informações musicais.

## Do Som Analógico ao Domínio da Frequência
Para compreender como um computador é capaz de analisar e interpretar fenômenos musicais, é fundamental entender o caminho que a informação percorre desde a sua origem na natureza até a sua modelagem matemática. Este processo envolve compreender a natureza física do som, os mecanismos técnicos necessários para capturá-lo digitalmente e, por fim, as ferramentas matemáticas que permitem traduzir esses dados em frequências compreensíveis. A seguir, serão abordados cada um desses pilares que conectam o mundo real ao processamento digital de sinais.

### O Som e as Ondas Sonoras
O som é um fenômeno físico produzido pela propagação de vibrações mecânicas em um meio material, como o ar, a água ou sólidos. Quando um instrumento musical é tocado ou uma pessoa fala, ocorre a vibração de um corpo, provocando variações de pressão que se propagam pelo meio na forma de ondas sonoras. Essas ondas transportam energia e, ao alcançarem o ouvido humano, são interpretadas pelo cérebro como diferentes sons.

As ondas sonoras podem ser descritas por diversas características físicas, sendo as mais importantes a frequência, a amplitude e o período. A frequência corresponde ao número de oscilações realizadas pela onda em um segundo e é medida em hertz (Hz). Essa grandeza está diretamente relacionada à percepção da altura do som: frequências mais elevadas são percebidas como sons agudos, enquanto frequências menores produzem sons graves. A amplitude representa a intensidade da vibração da onda e está associada ao volume percebido pelo ouvinte, enquanto o período corresponde ao tempo necessário para que uma oscilação completa seja realizada.

Na música, cada nota possui uma frequência fundamental característica. Como exemplo, a nota Lá da quarta oitava (A4), utilizada como referência para afinação de instrumentos musicais, possui frequência de 440 Hz. Entretanto, instrumentos diferentes podem produzir essa mesma nota apresentando características sonoras distintas. Isso ocorre porque, além da frequência fundamental, o som produzido é composto por diversas frequências adicionais, conhecidas como harmônicos, cuja combinação determina o timbre característico de cada instrumento.

 ![Ilustração das ondas de cada instrumento](Assets/imagem1.png)

Embora o sistema auditivo humano consiga distinguir naturalmente essas diferentes componentes sonoras, os computadores não interpretam o áudio da mesma maneira. Para um sistema computacional, um som é representado inicialmente apenas como uma sequência de valores numéricos que descrevem a variação da amplitude ao longo do tempo. Dessa forma, torna-se necessário utilizar técnicas matemáticas capazes de identificar as frequências presentes nesse sinal, permitindo sua análise e processamento, tema que será abordado nas próximas seções.

### Representação Digital do Áudio
Embora o som seja um fenômeno contínuo no mundo físico, os computadores somente conseguem processar informações em formato digital. Dessa forma, para que um sinal sonoro possa ser armazenado, analisado ou reproduzido por um sistema computacional, é necessário convertê-lo em uma sequência de valores numéricos por meio de um processo denominado digitalização do áudio.

A digitalização é realizada principalmente por duas etapas: a amostragem e a quantização. A amostragem consiste na captura periódica dos valores de amplitude do sinal analógico em intervalos de tempo regulares. O número de amostras coletadas por segundo é denominado taxa de amostragem e é medido em hertz (Hz). Quanto maior essa taxa, maior será a capacidade de representar fielmente o sinal original. Um exemplo bastante conhecido é o padrão utilizado em CDs de áudio, que emprega uma taxa de amostragem de 44.100 Hz, permitindo registrar frequências dentro da faixa audível pelo ser humano.

 ![Conversão analogico para digital](Assets/imagem2.jpg)

Após a amostragem, cada valor obtido passa pelo processo de quantização, no qual a amplitude do sinal é convertida para um valor discreto representável digitalmente. O conjunto dessas amostras forma uma sequência numérica que descreve a variação da amplitude do sinal ao longo do tempo. Para o computador, portanto, uma música não é inicialmente composta por notas musicais ou instrumentos, mas sim por milhares de valores organizados em sequência.

Esses dados podem ser armazenados em diferentes formatos de arquivo de áudio. Entre eles, destaca-se o formato WAV, amplamente utilizado em aplicações de processamento digital de sinais por armazenar o áudio sem perdas de qualidade decorrentes de compressão. Essa característica preserva as informações originais do sinal, tornando-o adequado para análises espectrais e experimentos computacionais.

Uma vez representado digitalmente, o sinal de áudio pode ser submetido a diferentes técnicas de processamento. Entre elas, destaca-se a Transformada de Fourier, capaz de converter a representação do sinal no domínio do tempo para o domínio da frequência, permitindo identificar as componentes espectrais que caracterizam o conteúdo musical analisado.

 ![Processo de discretização](Assets/imagem3.png)

### Transformada de Fourier
Após a digitalização, o sinal de áudio passa a ser representado por uma sequência de amostras que descrevem sua variação ao longo do tempo. Embora essa representação seja suficiente para armazenar e reproduzir o som, ela não permite identificar de forma direta quais frequências compõem o sinal. Para realizar essa análise, utiliza-se a Transformada de Fourier, uma das ferramentas matemáticas mais importantes do Processamento Digital de Sinais.

A Transformada de Fourier consiste em um método capaz de converter um sinal do domínio do tempo para o domínio da frequência. Enquanto no domínio do tempo é possível observar apenas como a amplitude do sinal varia ao longo dos instantes, no domínio da frequência torna-se possível identificar quais componentes espectrais estão presentes e qual a intensidade de cada uma delas.

De forma intuitiva, a Transformada de Fourier pode ser compreendida como um processo de decomposição de um sinal complexo em um conjunto de ondas senoidais mais simples, cada uma associada a uma frequência específica. Assim, um trecho musical executado por diferentes instrumentos pode ser analisado como a combinação de diversas frequências fundamentais e de seus respectivos harmônicos, permitindo compreender a estrutura espectral do áudio.

Essa mudança de representação é fundamental para diversas aplicações computacionais. Ao identificar as frequências presentes em um sinal, torna-se possível reconhecer notas musicais, analisar timbres, remover ruídos, aplicar filtros, desenvolver equalizadores e implementar sistemas capazes de identificar músicas ou comandos de voz. Em vez de trabalhar apenas com uma sequência de valores numéricos, o computador passa a interpretar as características espectrais do áudio, tornando sua análise significativamente mais eficiente.

 ![Combinação de ondas simples](Assets/imagem4.png)

No contexto deste trabalho, a Transformada de Fourier representa o principal mecanismo utilizado para extrair informações musicais de sinais digitalizados. Sua aplicação permitirá, na etapa prática da pesquisa, identificar as frequências predominantes presentes em arquivos de áudio e relacioná-las às respectivas notas musicais, demonstrando como computadores podem analisar e interpretar sinais sonoros de maneira automatizada.

## A Equação da Transformada Discreta de Fourier (DFT) 

Do ponto de vista estritamente matemático, a transição do sinal de áudio do domínio do tempo para o domínio da frequência baseia-se na Transformada Discreta de Fourier (DFT). Dado um sinal digital composto por uma sequência finita de N amostras discretas, denotadas por X[N], onde n representa o índice do instante de tempo (n=0,1, . . .,N-1), a componente de frequência X[K] para cada índice de frequência k é calculada por meio da equação:

![Combinação de ondas simples](Assets/imagem5.png)

Nessa formulação, X[K] representa o valor complexo do espectro, cujo módulo (amplitude) indica a intensidade daquela frequência específica no sinal de áudio, enquanto X[N] corresponde à amplitude da amostra no instante discretizado N. A base exponencial complexa que se decompõe em funções de cosseno e seno através da Identidade de Euler cumpre o papel de correlacionar o sinal original com ondas senoidais puras, operando sob a unidade imaginária j=-1 . Esse formalismo traduz numericamente o processo de decomposição espectral ao varrer as amostras digitais e extrair a contribuição de cada componente de frequência isolada. Contudo, a aplicação direta dessa equação exige um custo computacional de ordem O(N2) operações, o que introduz limitações severas para o processamento em tempo real e motiva a necessidade de técnicas de otimização algorítmica na etapa prática da pesquisa, como a Transformada Rápida de Fourier (FFT).


## Transformada Rápida de Fourier (FFT)
Embora a paternidade do algoritmo moderno da FFT seja atribuída a James Cooley e John Tukey em seu célebre artigo de 1965, a origem da técnica remonta aos manuscritos não publicados de Carl Friedrich Gauss em 1805. Gauss buscava interpolar as órbitas dos asteroides Pallas e Juno e desenvolveu um método de redução recursiva idêntico ao que hoje conhecemos como FFT. Contudo, como seu trabalho antecedeu a própria formalização de Joseph Fourier sobre séries trigonométricas (1822), a descoberta permaneceu ignorada por mais de um século.
A reemergência do algoritmo na década de 1960 ocorreu sob o contexto da Guerra Fria. John Tukey, membro do Comitê de Aconselhamento Científico do Presidente dos EUA, buscava uma forma computacionalmente eficiente de analisar sinais sísmicos para detectar testes nucleares subterrâneos na União Soviética sem a necessidade de inspeções presenciais. A implementação computacional desenvolvida junto a James Cooley reduziu o tempo de processamento da análise espectral em ordens de grandeza, viabilizando o processamento digital de sinais em larga escala.


## Algoritmo FFT Radix-2 Iterativa

Este repositório contém uma implementação da Transformada Rápida de Fourier (FFT) 1D usando o algoritmo **Radix-2 Cooley-Tukey** de forma iterativa (*in-place*).

### Formulação Matemática
O algoritmo utiliza o fator de rotação (*twiddle factor*) $W_N^k$:

$$W_N^k = e^{-i \frac{2\pi k}{N}}$$

A operação borboleta (*butterfly operation*) atualiza os pares de valores por:

$$
\begin{aligned}
X[k] &= u + v \cdot W_N^k \\
X[k + \text{metade}] &= u - v \cdot W_N^k
\end{aligned}
$$

### Código em Python

```python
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
```

## Aplicações da Transformada de Fourier na Música

Dentre as diversas aplicações da Transformada de Fourier no contexto do processamento de áudio e acústica musical, destacam-se:

* **Afinadores Digitais e Detecção de Pitch:** Identificação da frequência fundamental ($f_0$) do sinal para determinação da nota musical executada (por exemplo, a nota Lá4 em $440\text{ Hz}$);
* **Espectrogramas e Análise Timbrística:** Representação tridimensional (Tempo vs. Frequência vs. Magnitude) que possibilita analisar a "assinatura espectral" de cada instrumento por meio da distribuição de energia dos seus harmônicos;
* **Reconhecimento de Música (Identificação Acústica):** Geração de impressões digitais acústicas (*fingerprints*) baseadas na extração dos picos espectrais mais proeminentes do espectrograma ao longo do tempo (como implementado no algoritmo do Shazam);
* **Filtragem e Equalização:** Operação no domínio da frequência dada pela multiplicação do espectro do sinal $X(f)$ pela resposta em frequência de um filtro $H(f)$, permitindo a atenuação ou o ganho de faixas de frequências específicas e a subsequente reconstituição temporal por meio da Transformada Inversa (IFFT).

### 5.2. Implementação em Python: Decomposição de Notas Musicais

```python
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
```

## Referências

1. [Fundamental of music processing - audiolabs](https://www.audiolabs-erlangen.de/content/05_fau/professor/00_mueller/04_bookFMP/02_slides/Mueller_FMP_Preface.pdf)
   
2. [Identification and Analysis of Instrument Frequencies in Monophonic Music Based on FFT](https://dl.acm.org/doi/10.1145/3784013.3784045?__cf_chl_f_tk=BmoLl9memGZjwB.Lmh9CI6Ava_UvmjeU6m0ptQK7t9w-1783352165-1.0.1.1-0vqSEPitmUX_d.cekhBffcSZg34sdWVBQm9wXGdQnPs)
  
3. [Transformada de Fourier de Curto Prazo Explicada Facilmente - Youtube](https://www.youtube.com/watch?v=-Yxj3yfvY-4&t=1148)
   
4. [everything you need to know about fourier transform  | towards data science](https://towardsdatascience.com/everything-you-need-to-know-about-fourier-transform/)
   
5. [Transformada rapida de Fourier - Wikipedia](https://en.wikipedia.org/wiki/Fast_Fourier_transform)
    
6. [But what is the Fourier Transform? A visual introduction.](https://www.youtube.com/watch?v=spUNpyF58BY
)
7. [COOLEY, James W.; TUKEY, John W. An algorithm for the machine calculation of complex Fourier series. Mathematics of Computation, v. 19, n. 90, p. 297-301, 1965.](https://web.stanford.edu/class/cme324/classics/cooley-tukey.pdf)
    
8. [RAO, K. R.; KIM, Do Nyeon; HWANG, Jae Jeong. Fast Fourier Transform: algorithms and applications. Nova York: Springer, 2010.](https://www.researchgate.net/publication/392265666_Fourier_Transforms_Fourier_Series_and_the_FFT_Algorithm)
    
9. [BRACEWELL, Ronald N. The Fourier transform and its applications. 3. ed. Boston: McGraw-Hill, 2000.](https://scispace.com/pdf/the-fourier-transform-and-its-applications-iursr090ke.pdf)
    
10. [STEWART, James. Cálculo: volume 2. 8. ed. São Paulo: Cengage Learning, 2016.](https://www.stewartcalculus.com/)
