echo "Removing old configuration.."
rm -rfv constant.cuh DirsOfInputs.txt
echo "================================================"
echo "Linking new config for TanChau10m"
ln -s Inputs/TanChau10m/constant_TanChau10.cuh constant.cuh
ln -s Inputs/TanChau10m/DirsOfInputs.txt DirsOfInputs.txt
echo "================================================"
cat DirsOfInputs.txt
echo "================================================"
python rep.py --hour=500 --sediment=10 --bed_change=20 --pickup_dirs=Inputs/TanChau10m 
|& tee -a log_TanChau10m.txt
echo "================================================"
