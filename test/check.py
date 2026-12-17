import csv


def read_file(file_path):
    res = set()
    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file, delimiter="\t")

        for row in reader:
            if row[3] <= row[4]:
                res.add((row[0], row[3], row[4], row[-1]))
            else:
                res.add((row[0], row[4], row[3], row[-1]))

            # DEBUG
            # if row[0] == '232735686741':
            #     print(row)
            #     breakpoint()
    return res


def read_tsv(file_path):
    with open(file_path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file, delimiter="\t")

        for row in reader:
            yield row


def check_diff():
    file_before = 'train_rerun.tsv'
    file_after = 'train_rerun2.tsv'
    res_before = read_file(file_before)
    res_after = read_file(file_after)
    print(len(res_before))
    print(len(res_after))

    diff_in_before = list()
    for i in res_before:
        if not (i in res_after):
            print(i)
            diff_in_before.append(i)

    print("=" * 100)

    diff_in_after = list()
    for i in res_after:
        if not (i in res_before):
            print(i)
            diff_in_after.append(i)

    # DEBUG
    ex = ('232735686741', '84159', 'D008180', 'Association') # in before, missing in after
    #     if i[0] == ex[0]:
    #         print(i)

PAIR_TYPE_TO_TAG = {
      ('CHEMICAL', 'GENE'): ('CHEMICAL', 'GENE'),                    # DrugProt, unchanged
      ('drug', 'drug'): ('drug', 'drug'),                            # DDI, unchanged
      ('Chemical', 'Disease'): ('Chemical', 'Disease'),              # CDR, unchanged
      ('Gene', 'Gene'): ('GeneOrGeneProduct', 'GeneOrGeneProduct'),  # aimed / hprd rule
      ('Disease', 'Gene'): ('DiseaseOrPhenotypicFeature', 'GeneOrGeneProduct'),  # disgenet / emu
      ('Chemical', 'Gene'): ('ChemicalEntity', 'GeneOrGeneProduct'), # pharmgkb
      ('GeneOrGeneProduct', 'GeneOrGeneProduct'): ('GeneOrGeneProduct', 'GeneOrGeneProduct'),
      ('DiseaseOrPhenotypicFeature', 'GeneOrGeneProduct'): ('DiseaseOrPhenotypicFeature', 'GeneOrGeneProduct'),
      ('ChemicalEntity', 'GeneOrGeneProduct'): ('ChemicalEntity', 'GeneOrGeneProduct'),
      ('ChemicalEntity', 'DiseaseOrPhenotypicFeature'): ('ChemicalEntity', 'DiseaseOrPhenotypicFeature'),
      ('ChemicalEntity', 'ChemicalEntity'): ('ChemicalEntity', 'ChemicalEntity'),
}

def form_token(ent_type, is_src, is_start):
    temp = ent_type

    if is_src:
        temp = temp + 'Src'
    else:
        temp = temp + 'Tgt'

    if not is_start:
        temp = '/' + temp

    return '@' + temp + '$'


def check_entity_type2tag():
    file_path = "train_fix.tsv"
    # file_path = "test_fix.tsv"
    res = set()
    ex = ('GeneOrGeneProduct', 'DiseaseOrPhenotypicFeature', 'ChemicalEntity')
    not_ex = ('drug', 'GENE', 'Gene', 'Chemical', 'CHEMICAL', 'Disease')
    for row in read_tsv(file_path):
        res.add(row[1])
        res.add(row[2])
        pair = (row[1], row[2])
        pair = PAIR_TYPE_TO_TAG[pair]

        p1, p2 = pair
        token1 = form_token(p1, is_src=True, is_start=True)
        token2 = form_token(p2, is_src=False, is_start=True)
        if  not (token1 in row[7]): breakpoint()
        if  not (token2 in row[7]): breakpoint()

    # PASS



def check_dataset_tag():
    file_path = "train_fix.tsv"
    # file_path = "test_fix.tsv"
    ex = ['[CID]', '[Litcoin]', '[BC6PM]', '[AIMED]', '[DDI]', '[Drugprot]', '[DISGENET]', '[BC]', '[PC]', '[PubtatorAPI]', '[EUADR]']
    for row in read_tsv(file_path):
        is_contained = False
        for e in ex:
            is_contained = is_contained or (e in ex)
        assert is_contained
    # PASS


def get_all_special_tag():
    file_path = "train_fix.tsv"
    # file_path = "test_fix.tsv"
    res = set()
    for row in read_tsv(file_path):
        pair = (row[1], row[2])
        pair = PAIR_TYPE_TO_TAG[pair]

        p1, p2 = pair
        token1 = form_token(p1, is_src=True, is_start=True)
        token2 = form_token(p2, is_src=False, is_start=True)
        token1_end = form_token(p1, is_src=True, is_start=False)
        token2_end = form_token(p2, is_src=False, is_start=False)
        res.add(token1)
        res.add(token2)
        res.add(token1_end)
        res.add(token2_end)
        if  not (token1 in row[7]): breakpoint()
        if  not (token2 in row[7]): breakpoint()
        # if p1 == 'Chemical' or p2 == 'Chemical':
        #     breakpoint()

    return res


if __name__ == "__main__":
    # set from output of train.tsv
    dataset_tag = {
        '[CID]',
        '[Litcoin]',
        '[BC6PM]',
        '[AIMED]',
        '[DDI]',
        '[Drugprot]',
        '[DISGENET]',
        '[BC]',
        '[PC]',
        '[PubtatorAPI]',
        '[EUADR]'
    }


    out = {'@/CHEMICALSrc$',
         '@DiseaseOrPhenotypicFeatureSrc$',
         '@/drugSrc$',
         '@/ChemicalEntityTgt$',
         '@/DiseaseTgt$',
         '@/GeneOrGeneProductTgt$',
         '@GeneOrGeneProductSrc$',
         '@GENETgt$',
         '@DiseaseTgt$',
         '@/ChemicalSrc$',
         '@GeneOrGeneProductTgt$',
         '@ChemicalEntityTgt$',
         '@/GENETgt$',
         '@DiseaseOrPhenotypicFeatureTgt$',
         '@drugTgt$',
         '@/ChemicalEntitySrc$',
         '@/GeneOrGeneProductSrc$',
         '@/drugTgt$',
         '@CHEMICALSrc$',
         '@ChemicalSrc$',
         '@ChemicalEntitySrc$',
         '@/DiseaseOrPhenotypicFeatureSrc$',
         '@/DiseaseOrPhenotypicFeatureTgt$',
         '@drugSrc$'
    }

    from_code = {
        '@GeneOrGeneProductSrc$',
        '@DiseaseOrPhenotypicFeatureSrc$',
        '@ChemicalEntitySrc$',
        '@ChemicalSrc$',
        '@GeneSrc$',
        '@proteinSrc$',
        '@drugSrc$',
        '@CHEMICALSrc$',
        '@SequenceVariantSrc$',
        '@DiseaseSrc$',
        '@/GeneOrGeneProductSrc$',
        '@/DiseaseOrPhenotypicFeatureSrc$',
        '@/ChemicalEntitySrc$',
        '@/ChemicalSrc$',
        '@/GeneSrc$',
        '@/proteinSrc$',
        '@/drugSrc$',
        '@/CHEMICALSrc$',
        '@/SequenceVariantSrc$',
        '@/DiseaseSrc$',
        '@GeneOrGeneProductTgt$',
        '@DiseaseOrPhenotypicFeatureTgt$',
        '@ChemicalEntityTgt$',
        '@DiseaseTgt$',
        '@GeneTgt$',
        '@proteinTgt$',
        '@drugTgt$',
        '@GENETgt$',
        '@SequenceVariantTgt$',
        '@/GeneOrGeneProductTgt$',
        '@/DiseaseOrPhenotypicFeatureTgt$',
        '@/ChemicalEntityTgt$',
        '@/DiseaseTgt$',
        '@/GeneTgt$',
        '@/proteinTgt$',
        '@/drugTgt$',
        '@/GENETgt$',
        '@/SequenceVariantTgt$',
        '@/DiseaseTgt$',
    }

    all_tag = dataset_tag | out | from_code
    print(sorted(all_tag))
    print(len(all_tag))
