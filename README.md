# Data Runner

Jogo 2D feito em **Python + Pygame**, criado para a disciplina de Linguagem de Programação Aplicada.

Você controla um drone hacker numa cidade cyberpunk. Colete pacotes de dados para encher a barra de download e desvie dos lasers do sistema de segurança antes que ele te detecte.

## Como jogar

| Tecla | Ação |
|---|---|
| ↑ / ↓ | Navegar no menu |
| Enter | Confirmar |
| W / A / S / D | Mover o drone |

- **Objetivo:** coletar os pacotes de dados (cubo rosa) e desviar dos lasers vermelhos.
- **Fase 1:** colete 10 pacotes.
- **Fase 2:** colete 15 pacotes, em outra cidade.
- **Vitória:** encher a barra de download ("ACESSO CONCEDIDO").
- **Derrota:** perder as 3 vidas ("SISTEMA DETECTOU VOCE").

## Como rodar

### Pelo código

Requer Python 3.10 ou superior.

```bash
git clone https://github.com/dudabonini/data_runner.git
cd data_runner
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```

### Pelo executável (Windows)

Baixe o ZIP, extraia e abra `DataRunner.exe`. As pastas `images`, `sound` e `fonts` precisam ficar ao lado do exe.

Para gerar o executável:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name DataRunner main.py
```

## Estrutura do projeto

```
data_runner/
├── main.py              # ponto de entrada
├── game/
│   ├── Game.py          # janela e fluxo: menu → fase 1 → fase 2
│   ├── Menu.py          # tela inicial
│   ├── Level.py         # lógica da fase: colisões, vidas, HUD, fim de jogo
│   ├── Entity.py        # classe base (abstrata) de tudo que aparece na tela
│   ├── EntityFactory.py # cria as entidades pelo nome
│   ├── Background.py    # fundo com parallax
│   ├── Drone.py         # jogador
│   ├── Laser.py         # obstáculo
│   ├── Crystal.py       # pacote de dados coletável
│   └── const.py         # constantes (tamanho da janela, cores, velocidades)
├── images/
├── sound/
└── fonts/
```

Conceitos usados: programação orientada a objetos (herança, classe abstrata), padrão Factory, loop de jogo a 60 FPS, detecção de colisão com retângulos (`colliderect`) e parallax em camadas.

## Créditos

- **Desenvolvimento:** Eduarda Lima Bonini, com apoio das aulas práticas ofertadas pela faculdade.
- **Cenários (cidade futurista):** pack gratuito do Craftpix.
- **Músicas:** Freesound, licença CC0 (usuários szegvari e danlucaz).
- **Fonte:** [Press Start 2P](https://fonts.google.com/specimen/Press+Start+2P), licença OFL.
