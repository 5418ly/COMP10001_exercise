def concatenate_files(args1, args2, args3):
    with open(args1, 'r') as fp1:
        content1 = fp1.read()
        with open(args2, 'r') as fp2:
            content2 = fp2.read()
    with open(args3, 'w') as fp3:
        fp3.write(content1 + content2)