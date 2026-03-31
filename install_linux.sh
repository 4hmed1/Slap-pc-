#!/usr/bin/env bash
set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo ""
echo -e "${RED}  _____ _            ____   ____  ${NC}"
echo -e "${RED} / ____| |          |  _ \\ / ___| ${NC}"
echo -e "${RED}| (___ | | __ _ _ __| |_) | |     ${NC}"
echo -e "${RED} \\___ \\| |/ _\` | '__\\  __/| |     ${NC}"
echo -e "${RED} ____) | | (_| | |_) | |   | |___ ${NC}"
echo -e "${RED}|_____/|_|\\__,_| .__/|_|    \\____| ${NC}"
echo -e "${RED}                |_|  v1.0.0        ${NC}"
echo ""
echo -e "${YELLOW}Installing SlapPC for Linux...${NC}"
echo ""

if ! command -v python3 &>/dev/null; then
    echo -e "${RED}Python 3 not found. Installing...${NC}"
    sudo apt-get install -y python3 python3-pip python3-venv 2>/dev/null || \
    sudo dnf install -y python3 python3-pip 2>/dev/null || \
    sudo pacman -S --noconfirm python python-pip 2>/dev/null
fi

echo -e "✓ Python: $(python3 --version)"
echo -e "\n${YELLOW}Installing audio dependencies...${NC}"
sudo apt-get install -y portaudio19-dev python3-dev alsa-utils 2>/dev/null || \
sudo dnf install -y portaudio-devel python3-devel alsa-utils 2>/dev/null || \
sudo pacman -S --noconfirm portaudio alsa-utils 2>/dev/null || true

INSTALL_DIR="$HOME/.local/share/slappc"
mkdir -p "$INSTALL_DIR"
mkdir -p "$HOME/.local/bin"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$SCRIPT_DIR/app/"* "$INSTALL_DIR/"
mkdir -p "$INSTALL_DIR/assets"
cp -r "$SCRIPT_DIR/assets/"* "$INSTALL_DIR/assets/" 2>/dev/null || true

python3 -m venv "$HOME/.slappc/venv"
source "$HOME/.slappc/venv/bin/activate"
pip install --quiet --upgrade pip
pip install --quiet -r "$SCRIPT_DIR/requirements.txt"

cat > "$HOME/.local/bin/slappc" << EOF
#!/usr/bin/env bash
source "$HOME/.slappc/venv/bin/activate"
cd "$INSTALL_DIR"
python3 slappc.py "\$@"
EOF
chmod +x "$HOME/.local/bin/slappc"

mkdir -p "$HOME/.local/share/applications"
cat > "$HOME/.local/share/applications/slappc.desktop" << EOF
[Desktop Entry]
Name=SlapPC
Comment=Slap your PC. It screams back.
Exec=$HOME/.local/bin/slappc
Icon=$INSTALL_DIR/assets/icon.png
Type=Application
Categories=Utility;
StartupNotify=false
EOF

mkdir -p "$HOME/.config/autostart"
cp "$HOME/.local/share/applications/slappc.desktop" "$HOME/.config/autostart/"

echo ""
echo -e "${GREEN}✓✓✓ SlapPC installed successfully! ✓✓✓${NC}"
echo -e "Run it now: ${YELLOW}slappc${NC}"
slappc &
