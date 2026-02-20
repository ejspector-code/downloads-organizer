#!/bin/bash
# Double-click this file to organize your Downloads folder

cd "$(dirname "$0")"
echo "🗂️  Downloads Folder Organizer"
echo "=============================="
echo ""
python3 organizer.py ~/Downloads
echo ""
echo "✅ Done! Press any key to close..."
read -n 1 -s
