#!/bin/bash

SCRIPT="src/demo_android.py"
# Set the library path
export LD_LIBRARY_PATH=libs/:$LD_LIBRARY_PATH
INPUT_FOLDER="input/"

# Get the list of files in the input folder
FILES=($(ls $INPUT_FOLDER*.txt))

# Ask the user if they want to process all files or a specific one
echo "Do you want to process all files or select one? (all/select)"
read CHOICE

if [ "$CHOICE" == "select" ]; then
  # Display available files and prompt user to choose one
  echo "Available files:"
  select FILE in "${FILES[@]}"; do
    if [[ -n "$FILE" ]]; then
      echo "You selected $FILE"
      FILE_NAME=$(basename "$FILE")
      echo "Running script with $FILE_NAME"
      python3 $SCRIPT "$FILE_NAME"
      break
    else
      echo "Invalid selection"
    fi
  done
elif [ "$CHOICE" == "all" ]; then
  # Process all files
  for FILE in "${FILES[@]}"
  do
    FILE_NAME=$(basename "$FILE")
    echo "Running script with $FILE_NAME"
    python3 $SCRIPT "$FILE_NAME"
  done
else
  echo "Invalid option. Please enter 'all' or 'select'."
fi
