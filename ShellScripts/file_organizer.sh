#!/bin/bash
TARGET_DIR="$HOME/DeveloperPortfolio"
echo "Scanning repository: $TARGET_DIR"
echo "----------------------------------"
echo "Text files (.txt)   : $(find "$TARGET_DIR" -name "*.txt" | wc -l)"
echo "Shell scripts (.sh) : $(find "$TARGET_DIR" -name "*.sh" | wc -l)"
echo "Screenshots (.png)  : $(find "$TARGET_DIR" -name "*.png" | wc -l)"
echo "----------------------------------"
echo "Scan complete!"
