#Count vowels
word = input("Enter a word: ")
vowels_count = {'a':0, 'e':0, 'i':0, 'o':0, 'u':0}
for i in word.lower():
    if i in vowels_count.keys():
        vowels_count[i]+=1
print(sum(list(vowels_count.values())))

#solution 2
vowel_list = ['a', 'e', 'i', 'o', 'u']
vowel_count = 0
for i in word.lower():
    if i in vowel_list:
        vowel_count+=1
print(vowel_count)

#Character frequency
inp = input("Enter a word: ")
frequency_count = {}
for i in inp.lower():
    if i in frequency_count.keys():
        frequency_count[i]+=1
    else:
        frequency_count[i]=1
print(frequency_count)

#Reverse word order
input_word = "Python Selenium Pytest"
words_list = input_word.split()
words_list.reverse()
print(' '.join(words_list))

#Remove duplicate characters
input_string = input("Enter a word: ")
result_string = ""
for i in input_string.lower():
    if i not in result_string:
        result_string+=i
print(result_string)

#QA automation scenario
#Extract the HTTP status code and error message from the following string:
response = "Status: 404 | Message: Not Found"
response_list = response.split('|')
response_list = [(i.split(':')) for i in response_list]
for j in response_list:
    print(j[0]+':'+j[1])
