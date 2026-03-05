name=input("Enteryou name: ")
print(f"Good morning {name}")

letter='''Dear <|Name|>,
            You are selected!
            <|Date|>'''
print(letter.replace("<|Name|>","Aditya").replace("<|Date|>","11 sept 2025"))

name="I am a good boy"
index=name.find("  ")
print(index)
index=name.find("goo")
print(index)