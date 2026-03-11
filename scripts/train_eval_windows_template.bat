@echo off
setlocal enabledelayedexpansion

REM ===============================
REM Hard-coded local paths
REM ===============================
set WKWS_REPO=D:\2026VitalProject\VoiceAIAssistant\wekws
set DATA_ROOT=D:\2026VitalProject\VoiceAIAssistant\WeKwsTrainingData
set CONFIG=%WKWS_REPO%\configs\nihao_xiaotian_windows.yaml
set EXP_DIR=%DATA_ROOT%\exp\nihao_xiaotian

REM ===============================
REM 0) Generate train/dev/test lists
REM ===============================
python %WKWS_REPO%\tools\gen_wekws_manifest_windows.py
if errorlevel 1 goto :fail

REM ===============================
REM 1) Train
REM Note: Different weKWS versions may expose different entry scripts.
REM The block below auto-selects one available command.
REM ===============================
if exist %WKWS_REPO%\wekws\bin\train.py (
  python %WKWS_REPO%\wekws\bin\train.py --config %CONFIG%
) else (
  if exist %WKWS_REPO%\bin\train.py (
    python %WKWS_REPO%\bin\train.py --config %CONFIG%
  ) else (
    echo [ERROR] train.py not found. Check your weKWS repo layout.
    goto :fail
  )
)
if errorlevel 1 goto :fail

REM ===============================
REM 2) Score / Evaluate on dev & test
REM ===============================
if exist %WKWS_REPO%\wekws\bin\score.py (
  python %WKWS_REPO%\wekws\bin\score.py --config %CONFIG% --checkpoint %EXP_DIR%\final.pt --data %DATA_ROOT%\data\nihao_xiaotian\dev_list.txt --output %EXP_DIR%\dev.score
  if errorlevel 1 goto :fail
  python %WKWS_REPO%\wekws\bin\score.py --config %CONFIG% --checkpoint %EXP_DIR%\final.pt --data %DATA_ROOT%\data\nihao_xiaotian\test_list.txt --output %EXP_DIR%\test.score
  if errorlevel 1 goto :fail
) else (
  if exist %WKWS_REPO%\bin\score.py (
    python %WKWS_REPO%\bin\score.py --config %CONFIG% --checkpoint %EXP_DIR%\final.pt --data %DATA_ROOT%\data\nihao_xiaotian\dev_list.txt --output %EXP_DIR%\dev.score
    if errorlevel 1 goto :fail
    python %WKWS_REPO%\bin\score.py --config %CONFIG% --checkpoint %EXP_DIR%\final.pt --data %DATA_ROOT%\data\nihao_xiaotian\test_list.txt --output %EXP_DIR%\test.score
    if errorlevel 1 goto :fail
  ) else (
    echo [WARN] score.py not found. Please run your version-specific eval script manually.
  )
)

REM ===============================
REM 3) Threshold sweep (example)
REM ===============================
python %WKWS_REPO%\tools\threshold_sweep.py --score_file %EXP_DIR%\dev.score --start 0.10 --end 0.95 --step 0.05
if errorlevel 1 (
  echo [WARN] threshold_sweep.py not found, skip this step.
)

echo [DONE] training/evaluation pipeline finished.
exit /b 0

:fail
echo [FAIL] pipeline stopped.
exit /b 1
