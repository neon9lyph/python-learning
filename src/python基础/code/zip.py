def pair_files_with_encodings(files, encodings):
    if len(files) != len(encodings):
        raise ValueError("files 和 encodings 的长度必须一致")
    print(list(zip(files, encodings)))
    return [
        {"file": file, "encoding": encoding} for file, encoding in zip(files, encodings)
    ]


test_files = [
    "document/python1.txt",
    "document/python2.txt",
    "document/python3.txt",
    "document/python4.txt",
    "document/python5.txt",
]
encodings = ["UTF-8", "GBK", "GBK", "UTF-8", "GBK"]

result = pair_files_with_encodings(test_files, encodings)
print(result)
