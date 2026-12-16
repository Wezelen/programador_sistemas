/*
Escreva um programa em javascript que permita salvar informações de um recruta. As informações a serem salvas são:

o primeiro nome
o sobrenome
o campo de estudo
o ano de nascimento
Depois o programa deve exibir o nome completo do recruta, seu campo de estudo e sua idade (apenas baseada no ano de nascimento).
*/

let nome = window.prompt("Digite seu nome: ");
let sobrenome = window.prompt("Digite seu sobrenome: ");
let campoEstudo = window.prompt("Digite seu campo de estudos: ");
let nascimento = window.prompt("Digite sua data de nascimento: ");
let idade = 2026 - nascimento

window.alert("nome completo: ", nome + " " + sobrenome);
window.alert("area de atuação: ", campoEstudo);
window.alert("idade: " + idade);