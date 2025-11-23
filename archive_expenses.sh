#!/bin/bash

ARCHIVE_DIR="archives"
LOG_FILE="archive_log.txt"

# Create archive directory if it doesn't exist
if [ ! -d "$ARCHIVE_DIR" ]; then
    mkdir "$ARCHIVE_DIR"
fi

echo "Choose an action:"
echo "1. Archive an expense file"
echo "2. Search in archive by date (YYYY-MM-DD)"
echo "3. Exit"
read -p "Enter option: " option

if [ "$option" == "1" ]; then
    read -p "Enter the expense file name to archive (e.g., expenses_2025-11-07.txt): " file
    if [ -f "$file" ]; then
        mv "$file" "$ARCHIVE_DIR/"
        echo "$(date '+%Y-%m-%d %H:%M:%S') - Archived $file" >> "$LOG_FILE"
        echo "File archived successfully."
    else
        echo "File not found!"
    fi

elif [ "$option" == "2" ]; then
    read -p "Enter date to search (YYYY-MM-DD): " date
    search_file="$ARCHIVE_DIR/expenses_$date.txt"
    if [ -f "$search_file" ]; then
        cat "$search_file"
    else
        echo "No archived file found for this date."
    fi

elif [ "$option" == "3" ]; then
    echo "Exiting..."
    exit 0

else
    echo "Invalid option!"
fi
