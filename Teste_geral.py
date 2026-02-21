from Objetos import *
from Equipamento import *

print("Teste Geral ")

nome_us = input("Nome do player: ")
player = Caracter(nome_us,35, 35, 8, 10, 8, 0, 2,2)

batalha(player, Slime) 
batalha(player, Morcego)
batalha(player, Aguia)
batalha(player, RatoGigante)

print("\n\n")

# EQUIPAMENTOS
FoiceDupla.EquiparItem(player)
Adaga.EquiparItem(player)
Espada.EquiparItem(player)
Arm1.EquiparItem(player)
Arm2.EquiparItem(player)


print("\n\n")
RatoGigante = Inimigo("Rato Gigante",12,11,3,1,5,randint(3,4))
Slime = Inimigo("Slime",15,12,4,1,5,randint(3,6))
Morcego = Inimigo("Morcego",13,11,3,1,5,randint(2,4))
Aguia = Inimigo("Águia",18,15,5,1,5,randint(10,11))

batalha(player, Slime) 
batalha(player, Morcego)
batalha(player, Aguia)
batalha(player, RatoGigante)
batalha(player, Slime) 
