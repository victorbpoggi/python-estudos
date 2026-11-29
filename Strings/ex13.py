#Com nome = " Maria ", mostre o nome sem os espaços do início e do fim.
nome = "  Maria  "
#Antes
print(f"[{nome}]")
#Depois
print(f"[{nome.strip()}]")

#Com nome = "jOÃO pedro SILVA", mostre João Pedro Silva.
nome2 = "jOÃO pedro SILVA"
print(nome2.title())

#Com nome = " jOÃO pedro ", mostre o nome sem espaços nas pontas E em formato de título, numa linha só.
nome3 = " jOÃO pedro "
print(f"[{nome3.strip().title()}]")

#Com nome = " Ana ", mostre o tamanho antes e depois de limpar.
nome4 = " Ana "
nome_limpo = nome4.strip()
print(f"Antes: {len(nome4)}\nDepois: {len(nome_limpo)}")

