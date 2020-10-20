echo "Removing old configuration.."
rm -rfv constant.cuh DirsOfInputs.txt
echo "================================================"
echo "Linking new config for Sadec30m"
ln -s Inputs/Sadec30m/constant_Sadec30m.cuh constant.cuh
ln -s Inputs/Sadec30m/DirsOfInputs.txt DirsOfInputs.txt
echo "================================================"
cat DirsOfInputs.txt
echo "================================================"
python rep.py --hour=500 --sediment=1 --bed_change=1 --pickup_dirs=Inputs/Sadec30m 
#|& tee -a log_TanChau20m.txt
echo "================================================"
