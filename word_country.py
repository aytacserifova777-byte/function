def count_words(text):
    words= text.lower().split()
    result={}
    for word in words:
        if word in result:
           result[word] += 1
        else:
           result[word] = 1
    return result 
text =input ("soz daxil edin")
words = count_words(text)
print ("sozlerin sayi:",words)

if words:
    max_word = max(word,key=word.get)
    print(f"en cox tekrarlanan soz :{max_word}({words[max_word]}defe)")
else :
    print ("metn dail edilmeyib,")
