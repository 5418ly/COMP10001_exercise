def matching_codons(comp, pool1, pool2):
    ret = []
    for value in pool1:
        for target in pool2:
            if comp[value[0]] == target[0] and comp[value[1]] ==target[1] and comp[value[2]] == target[2]:
                ret.append((value,target))
    return ret

'''
complements = {'A':'T', 'C':'G', 'T':'A', 'G':'C'}
pool1 = ['AAG', 'TAC', 'CGG', 'GAT', 'TTG', 'GTG', 'CAT', 'GGC', 'ATT', 'TCT']
pool2 = ['TAA', 'CTA', 'AAC', 'TTC', 'AGA', 'CCC', 'CCG', 'GTA']
print(matching_codons(complements, pool1, pool2))
'''