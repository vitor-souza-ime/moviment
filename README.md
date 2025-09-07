# Detecção de Movimento com OpenCV em Python

Este projeto implementa um sistema de detecção de movimento em tempo real utilizando a webcam do computador e a biblioteca OpenCV em Python. O programa captura continuamente os frames da câmera, identifica alterações significativas entre eles e salva automaticamente imagens coloridas quando um movimento é detectado.

O objetivo é fornecer um exemplo prático de visão computacional, aplicável em monitoramento de ambientes, vigilância, rastreamento de objetos e automação.

## Funcionalidades

- Captura de vídeo em tempo real a partir da webcam.
- Detecção de movimento comparando cada frame com um background de referência.
- Identificação de áreas em movimento com contornos e retângulos destacados.
- Salvamento automático de imagens coloridas quando movimento é detectado.
- Atualização contínua do background para permitir a detecção de novos movimentos.
- Interface simples para visualização do vídeo com destaque do movimento.

## Pré-requisitos

- Python 3.x
- OpenCV
- NumPy

## Instalação

1. Clone este repositório:

```bash
git clone https://github.com/vitor-souza-ime/moviment.git
cd moviment
````

2. (Opcional, recomendado) Crie e ative um ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Instale as dependências:

```bash
pip install opencv-python numpy
```

## Uso

Para executar o programa, basta rodar o arquivo `main.py`:

```bash
python main.py
```

Durante a execução:

* A janela "Movimento Detectado" exibirá o vídeo da webcam com retângulos verdes ao redor das regiões em movimento.
* Sempre que houver movimento significativo, uma imagem colorida será salva automaticamente na pasta do projeto com o nome no formato `movimento_AAAAmmdd-HHMMSS.jpg`.
* Para encerrar o programa, pressione a tecla `q`.

## Estrutura do projeto

```
moviment/
├── main.py          # Código principal de detecção de movimento
└── README.md        # Documentação do projeto
```

## Observações

* Ajuste o valor do parâmetro `cv2.contourArea` dentro do código para calibrar a sensibilidade do sistema a movimentos menores ou maiores.
* É recomendável executar o projeto em um ambiente com boa iluminação para melhores resultados.
* O código foi desenvolvido em Python 3 e testado em sistemas Linux e Windows.

## Licença

Este projeto é distribuído sob a licença MIT. Você pode usar, modificar e distribuir livremente, desde que mantenha os créditos ao autor.



```
