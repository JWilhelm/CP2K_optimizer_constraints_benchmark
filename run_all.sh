#!/bin/bash
# Run every input of runs/ with one binary; outputs go next to a copy of the input in results_<name>/<run type>/<constraint>/
# Usage: run_all.sh <cp2k.psmp> <CP2K data directory> <name> <parallel runs> [filter]
set -u
export CP2K_BINARY=$1 CP2K_DATA_DIR=$2 RESULTS=$PWD/results_$3 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
one_run() {
  folder=$RESULTS/${1#runs/}
  rm -rf "$folder"; mkdir -p "$folder"; cp "$1"/* "$folder"; cd "$folder"
  nice -n 10 timeout 300 mpirun --bind-to none -n 1 "$CP2K_BINARY" -i run.inp -o run.out > run.stdout 2>&1
  echo $? > exit_code
  rm -f ./*.restart* ./*.Hessian ./*.bak* ./*.cif RESTART*
}
export -f one_run
ls -d runs/*/* | grep -E "${5:-.}" | xargs -P "$4" -I{} bash -c 'one_run {}'
