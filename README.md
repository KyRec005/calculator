#Calculator


A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
## How to run it
Run: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.
Use the command "./check.sh"
##Files used
The files used for this project were:
batch_runner.py, batch_calculator.py, data/normal.csv, data/mixed.csv, EVIDENCE.md
##Commands used
Commands, after completing the function:

  python3 batch_runner.py data/normal.csv results.csv
  python3 batch_runner.py data/mixed.csv mixed-results.csv
  python3 -m pytest
  
Setting up the docker image:
  
docker build -t localhost/batch-calculator:latest . > evidence/docker-build.txt 2>&1

docker run --rm -v "$(pwd)/data:/data:ro,Z" -v "$(pwd)/evidence:/out:Z" localhost/batch-calculator:latest /data/normal.csv /out/docker-normal-results.csv

docker run --rm -v "$(pwd)/data:/data:ro,Z" -v "$(pwd)/evidence:/out:Z" localhost/batch-calculator:latest /data/mixed.csv /out/docker-mixed-results.csv > evidence/docker-mixed-stdout.txt 2> evidence/docker-mixed-stderr.txt
  
  
Compare the container native and outputs:
  
diff -u evidence/native-normal-results.csv evidence/docker-normal-results.csv
diff -u evidence/native-mixed-results.csv evidence/docker-mixed-results.csv

Hook installation:

chmod +x scripts/check.sh scripts/pre-commit
cp scripts/pre-commit .git/hooks/pre-commit


