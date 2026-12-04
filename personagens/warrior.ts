import { Util } from "../util.js"
import { Personagem } from "../personagem.js"

export default class Warrior extends Personagem{
    
    private _forca: number
    private _agilidade: number
    constructor(nome: string){
        super(nome)

        this._armadura = Util.randomizar(100)
        this._vidaMaxima = Util.randomizar(100)
        this._vidaAtual = 100
        this._forca = Util.randomizar(100)
        this._agilidade = Util.randomizar(100)

    }
    public abstract atacar(): string
}