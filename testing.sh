# cp "test_results.tsv" "out_biorex_results.tsv"
cp "logits.tsv"  "out_biorex_results.tsv"

in_biorex_test="datasets-fix/biorex/processed/test.tsv"
in_test_tsv_file="${in_biorex_test}"

python src/utils/run_pubtator_eval.py --exp_option 'biored_eval' \
  --in_gold_tsv_file "${in_test_tsv_file}" \
  --in_pred_tsv_file "out_biorex_results.tsv" \
  --out_bin_result_file "out_biorex_bin_results.txt" \
  --out_result_file "out_biorex_results.txt" \
  --out_pred_pubtator_file "out_biorex_bin_results.pubtator"
