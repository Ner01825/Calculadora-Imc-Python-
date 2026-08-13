peso = float(input("Qual é o seu Peso? (kg)"))
altura = float(input("Qual sua Altura? (m)"))
imc =  peso / (altura ** 2)
print("o IMC dessa pessoa é de {:.1f}".format(imc))


if imc <18.5:
       print("Você está ABAIXO do peso normal (◞‸ ◟)")

       
elif imc >= 18.5 and imc <25:
      print(" Parbéns vocé está no pesoa ideal ദ്ദി◝ ⩊ ◜.ᐟ ")   

elif 25<= imc < 30:
     print("Você está em SOBREPESO (｡•́︿•̀｡) ")

elif 30<= imc <40:
    print("Você está Obesidade (｡•́︿•̀｡) ")   

elif imc >=  40:
    print("Vocé está na Obesidade Mórbida (O_O)! ")      
       






