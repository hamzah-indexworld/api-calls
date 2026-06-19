import requests

ask = True

while ask == True:  
    print('1, Country Details')
    print('2, Exit')
    option = input('Choose Option: ')

    if not option:
        print('enter valid input')
        continue

    if not option.isdigit():
        print('only number is allowed')
        continue


    if option == '2':
        ask = False

    elif option == '1':
        user_input = input('Enter country name: ')

        if not user_input:
            print('enter valid input')
            continue

        if not user_input.replace(' ', '').isalpha():
            print('input should be alphabets only')
            continue


        res = requests.get(f'https://www.apicountries.com/name/{user_input}')
        if not res:
            print('country not exist')
            continue

        data = res.json()        
        currencies = []
        languages = []

        for x in data:
            name = x.get('name')
            capital = x.get('capital')
            region = x.get('region')
            subregion = x.get('subregion')
            population = x.get('population')
            area = x.get('area')

            for curr in x.get('currencies', []):
                currencies.append(curr.get('name'))
            
            for lang in x.get('languages', []):
                languages.append(lang.get('name'))


        print('country: ', name)
        print('capital: ', capital)
        print('region: ', region)
        print('sub-region: ', subregion)
        print('population: ', population)
        print('area: ', area)
        print('currencies: ', currencies)
        print('languages: ', languages)        

    else:
        print('wrong input')
        continue
