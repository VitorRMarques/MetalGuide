import promptSync from "prompt-sync";

import Personagem from "./game.js"

import  Priest  from "./personagens/priest.js"
import  Mage  from "./personagens/mago.js"
import  Warrior  from "./personagens/warrior.js"

let mage : Personagem = new Mage("Vitor Mage")
let priest: Personagem = new Priest("Vitor Priest")
let warrior: Personagem = new Warrior("Vitor Warrior")

const personagens: Personagem[] = []

personagens.push(mage)
personagens.push(priest)
personagens.push(warrior)

personagens.forEach((p) => console.log(p.atacar()))
