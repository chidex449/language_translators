igbo = {
    'hello': 'ndeewo',
    'food': 'nri',
    'water': 'mmiri',
    'thank you': 'daalụ',
    'school': 'ụlọ akwụkwọ',
    'book': 'akwụkwọ',
    'love': 'ịhụnanya',
    'friend': 'enyi',
    'family': 'ezinụlọ',
    'money': 'ego',
    'car': 'ụgbọala',
    'road': 'ụzọ',
    'city': 'obodo',
    'work': 'ọrụ',
    'time': 'oge',
    'day': 'ụbọchị',
    'night': 'abalị',
    'sun': 'anyanwụ',
    'moon': 'ọnwa',
    'child': 'nwa'
}

choice = input('Choose a language: ').lower()

if choice == 'igbo':
    word = input('Enter an English word: ').lower()
    if word in igbo:
        print(igbo[word])
    else:
        print('The word is not in the dictionary, try another.')
else:
    print('Invalid option')