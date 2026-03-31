#!/usr/bin/env bash
# SlapPC — Linux Installer
# Works on Ubuntu/Debian, Fedora/RHEL, Arch Linux
set -e
 
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'
 
REPO="https://github.com/4hmed1/Slap-pc-"
RAW="https://raw.githubusercontent.com/4hmed1/Slap-pc-/main"
INSTALL_DIR="$HOME/.local/share/slappc"
VENV_DIR="$HOME/.slappc/venv"
BIN="$HOME/.local/bin/slappc"
DESKTOP="$HOME/.local/share/applications/slappc.desktop"
AUTOSTART="$HOME/.config/autostart/slappc.desktop"
TMP_DIR="$(mktemp -d)"
 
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
 
# ── 1. Detect distro and package manager ─────────────────────────────────────
if command -v apt-get &>/dev/null; then
    PKG_MANAGER="apt"
elif command -v dnf &>/dev/null; then
    PKG_MANAGER="dnf"
elif command -v pacman &>/dev/null; then
    PKG_MANAGER="pacman"
else
    echo -e "${RED}ERROR: Could not detect package manager (apt/dnf/pacman).${NC}"
    echo "Please install Python 3, pip, portaudio, and alsa-utils manually."
    exit 1
fi
 
echo -e "${CYAN}Detected package manager: ${PKG_MANAGER}${NC}"
 
# ── 2. Install system dependencies ──────────────────────────────────────────
echo -e "\n${YELLOW}Installing system dependencies...${NC}"
case "$PKG_MANAGER" in
    apt)
        sudo apt-get update -qq
        sudo apt-get install -y \
            python3 python3-pip python3-venv python3-dev \
            portaudio19-dev alsa-utils libgirepository1.0-dev \
            curl git 2>/dev/null || true
        ;;
    dnf)
        sudo dnf install -y \
            python3 python3-pip python3-devel \
            portaudio-devel alsa-utils \
            curl git 2>/dev/null || true
        ;;
    pacman)
        sudo pacman -Sy --noconfirm \
            python python-pip \
            portaudio alsa-utils \
            curl git 2>/dev/null || true
        ;;
esac
 
# Verify Python
if ! command -v python3 &>/dev/null; then
    echo -e "${RED}ERROR: Python 3 is required but could not be installed.${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Python: $(python3 --version)${NC}"
 
# ── 3. Download SlapPC from GitHub ──────────────────────────────────────────
echo -e "\n${YELLOW}Downloading SlapPC...${NC}"
if command -v git &>/dev/null; then
    git clone --depth=1 "$REPO.git" "$TMP_DIR/slappc" 2>/dev/null || {
        echo "Git clone failed, trying curl..."
        curl -fsSL "$REPO/archive/refs/heads/main.tar.gz" | tar -xz -C "$TMP_DIR"
        mv "$TMP_DIR"/Slap-pc-* "$TMP_DIR/slappc" 2>/dev/null || true
    }
else
    curl -fsSL "$REPO/archive/refs/heads/main.tar.gz" | tar -xz -C "$TMP_DIR"
    mv "$TMP_DIR"/Slap-pc-* "$TMP_DIR/slappc" 2>/dev/null || true
fi
echo -e "${GREEN}✓ Downloaded${NC}"
 
# ── 4. Install app files ─────────────────────────────────────────────────────
echo -e "\n${YELLOW}Installing app...${NC}"
mkdir -p "$INSTALL_DIR"
cp -r "$TMP_DIR/slappc/app/"* "$INSTALL_DIR/"
mkdir -p "$INSTALL_DIR/assets"
cp -r "$TMP_DIR/slappc/assets/"* "$INSTALL_DIR/assets/" 2>/dev/null || true
mkdir -p "$HOME/.local/bin"
echo -e "${GREEN}✓ App files installed to $INSTALL_DIR${NC}"
 
# ── 5. Create Python virtual environment ────────────────────────────────────
echo -e "\n${YELLOW}Setting up Python environment...${NC}"
mkdir -p "$HOME/.slappc"
python3 -m venv "$VENV_DIR"
source "$VENV_DIR/bin/activate"
pip install --quiet --upgrade pip
 
echo -e "${YELLOW}Installing Python dependencies (may take a minute)...${NC}"
pip install --quiet \
    "sounddevice>=0.4.6" \
    "numpy>=1.24.0" \
    "pynput>=1.7.6" \
    "pystray>=0.19.5" \
    "Pillow>=10.0.0" \
    "pygame>=2.5.0"
 
echo -e "${GREEN}✓ Python dependencies installed${NC}"
deactivate
 
# ── 6. Create launcher script ────────────────────────────────────────────────
echo -e "\n${YELLOW}Creating launcher...${NC}"
cat > "$BIN" << LAUNCHER
#!/usr/bin/env bash
source "$VENV_DIR/bin/activate"
cd "$INSTALL_DIR"
exec python3 slappc.py "\$@"
LAUNCHER
chmod +x "$BIN"
echo -e "${GREEN}✓ Launcher created at $BIN${NC}"
 
# ── 7. Add ~/.local/bin to PATH if not already there ────────────────────────
if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
    echo -e "\n${YELLOW}Adding ~/.local/bin to PATH...${NC}"
    SHELL_RC=""
    if [[ "$SHELL" == *"zsh"* ]]; then
        SHELL_RC="$HOME/.zshrc"
    elif [[ "$SHELL" == *"bash"* ]]; then
        SHELL_RC="$HOME/.bashrc"
    fi
    if [[ -n "$SHELL_RC" ]]; then
        echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$SHELL_RC"
        export PATH="$HOME/.local/bin:$PATH"
        echo -e "${GREEN}✓ PATH updated in $SHELL_RC${NC}"
    fi
fi
 
# ── 8. Desktop entry ─────────────────────────────────────────────────────────
mkdir -p "$HOME/.local/share/applications"
cat > "$DESKTOP" << DESKTOP_ENTRY
[Desktop Entry]
Name=SlapPC
Comment=Slap your PC. It screams back.
Exec=$BIN
Icon=$INSTALL_DIR/assets/icon.png
Type=Application
Categories=Utility;
StartupNotify=false
DESKTOP_ENTRY
 
mkdir -p "$HOME/.config/autostart"
cp "$DESKTOP" "$AUTOSTART"
echo -e "${GREEN}✓ Desktop entry created${NC}"
 
# ── 9. Cleanup ────────────────────────────────────────────────────────────────
rm -rf "$TMP_DIR"
 
# ── 10. Done ─────────────────────────────────────────────────────────────────
echo ""
echo -e "${GREEN}╔═══════════════════════════════════════╗${NC}"
echo -e "${GREEN}║   ✓✓✓ SlapPC installed! ✓✓✓          ║${NC}"
echo -e "${GREEN}╚═══════════════════════════════════════╝${NC}"
echo ""
echo -e "Run it now:  ${YELLOW}slappc${NC}"
echo -e "Or find it in your application menu under Utilities."
echo ""
echo -e "${CYAN}If 'slappc' is not found, open a new terminal and try again.${NC}"
echo ""
 
# Launch it
"$BIN" &
