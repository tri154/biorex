python pubmed_download.py
wget https://ftp.ncbi.nlm.nih.gov/pub/lu/BioREx/datasets.zip
unzip datasets.zip -d datasets
hf download ledas/biorex_pretrained --local-dir .
mv biorex_pretrained biorex_model
