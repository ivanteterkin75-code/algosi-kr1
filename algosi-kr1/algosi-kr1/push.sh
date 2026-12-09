#!/usr/bin/env bash
# Запускать из папки algosi-kr1:  bash push.sh
set -e
git init
git add .
git commit -m "Решения ПР1-ПР5: код, отчёты, README"
git branch -M main
git remote add origin https://github.com/ivanteterkin75-code/algosi-kr1.git
git push -u origin main
