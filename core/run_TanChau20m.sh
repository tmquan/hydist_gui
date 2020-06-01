echo "Removing old configuration.."
rm -rfv constant.cuh DirsOfInputs.txt
echo "================================================"
echo "Linking new config for TanChau20m"
ln -s Inputs/TanChau20m/constant_TanChau20.cuh constant.cuh
ln -s Inputs/TanChau20m/DirsOfInputs.txt DirsOfInputs.txt
echo "================================================"
cat DirsOfInputs.txt
echo "================================================"
python rep.py --hour=500 --sediment=1000 --bed_change=1000 --pickup_dirs=Inputs/TanChau20m 
#|& tee -a log_TanChau20m.txt
echo "================================================"
