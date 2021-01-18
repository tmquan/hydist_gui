echo "Removing old configuration.."
rm -rfv constant.cuh DirsOfInputs.txt
echo "================================================"
echo "Linking new config for current scenario (20m)"
ln -s Inputs/cache/constant.cuh constant.cuh
ln -s Inputs/cache/DirsOfInputs.txt DirsOfInputs.txt
echo "================================================"
cat DirsOfInputs.txt
echo "================================================"
python rep.py --hour=500 --sediment=10 --bed_change=20 --pickup_dirs=Inputs/cache 
|& tee -a log_cache.txt
echo "================================================"
