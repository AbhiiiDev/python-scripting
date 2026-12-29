def CountWords(text:str) -> list[tuple[str, int]]:
    words=text.split()
    counts={}
    for word in words:
     counts[word]=counts.get(word,0)+1
    result=sorted(counts.items(),key=lambda pair:pair[1],reverse=True)
    return result
text = "the quick brown fox jumps over the lazy dog the end"
print(CountWords(text)[:2])