from pdb import Restart
import sys
import os

print("Olá, informe seu peso: ");
x = float (input());
print("Agora informe sua altura: ");
y = float (input());

print("Seu IMC é igual a:");
IMC = (x/y**2);
resultado = round(IMC)
print (resultado); 

if IMC < 18: print("Você está abaixo do peso");
if IMC >= 18.5 and IMC <=24.9: print("Você está com peso normal");
if IMC >= 25 and IMC <=29.9: print("Você está com sobrepeso");
if IMC >= 30: print("EAE THAÍS CARLA KKKKKKKK");

