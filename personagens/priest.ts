import { Util } from "../util.js"
import {Personagem} from "../personagem.js"

export default class Priest extends Personagem {
    
    private _espirito: number
    private _versatilidade: number
    constructor(nome: string){
        super(nome)
        this._armadura = Util.randomizar(100)
        this._vidaMaxima = Util.randomizar(100)
        this._vidaAtual = 100
        this._espirito = Util.randomizar(100)
        this._versatilidade = Util.randomizar(100)
    }
    public atacar(): string{
        return "Ataque do padre"
    }
    public defender(atacante: Personagem): number{
        throw new Error("Method not implemented.")
    }
}